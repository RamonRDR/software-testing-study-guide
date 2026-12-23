from dataclasses import FrozenInstanceError

import pytest

from stockroom.rules import InsufficientStock, Product, needs_restock, receive, remove


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


def test_receive_adds_units():
    assert receive(make_product(quantity=10), 5).quantity == 15


def test_remove_takes_units():
    assert remove(make_product(quantity=10), 3).quantity == 7


def test_remove_can_empty_the_stock():
    assert remove(make_product(quantity=10), 10).quantity == 0


def test_remove_rejects_more_than_the_stock():
    with pytest.raises(InsufficientStock, match="CAB-001 has 10 units, cannot remove 11"):
        remove(make_product(quantity=10), 11)


def test_operations_return_a_new_product():
    product = make_product(quantity=10)
    receive(product, 5)
    remove(product, 5)
    assert product.quantity == 10


def test_product_cannot_be_changed_in_place():
    product = make_product(quantity=10)
    with pytest.raises(FrozenInstanceError):
        product.quantity = 0


@pytest.mark.parametrize("operation", [receive, remove])
@pytest.mark.parametrize("amount", [0, -1])
def test_amount_must_be_positive(operation, amount):
    with pytest.raises(ValueError, match="amount must be at least 1"):
        operation(make_product(), amount)


@pytest.mark.parametrize("amount", [1.5, "3", None, True])
def test_amount_must_be_a_whole_number(amount):
    with pytest.raises(TypeError, match="amount must be a whole number"):
        receive(make_product(), amount)


@pytest.mark.parametrize(("quantity", "expected"), [(3, True), (4, True), (5, False)])
def test_restock_at_or_below_the_reorder_point(quantity, expected):
    assert needs_restock(make_product(quantity=quantity, reorder_point=4)) is expected


@pytest.mark.parametrize("field", ["sku", "name"])
def test_text_fields_must_be_text(field):
    with pytest.raises(TypeError, match=f"{field} must be text"):
        make_product(**{field: None})


@pytest.mark.parametrize("sku", ["", "cab-001", "CAB001", "CAB-0011", "CAB-001\n"])
def test_sku_must_match_the_format(sku):
    with pytest.raises(ValueError, match="sku must look like ABC-123"):
        make_product(sku=sku)


@pytest.mark.parametrize("name", ["", "   "])
def test_name_must_not_be_empty(name):
    with pytest.raises(ValueError, match="name must not be empty"):
        make_product(name=name)


@pytest.mark.parametrize("field", ["quantity", "reorder_point"])
def test_stock_numbers_accept_zero_and_reject_negatives(field):
    assert getattr(make_product(**{field: 0}), field) == 0
    with pytest.raises(ValueError, match=f"{field} must be at least 0"):
        make_product(**{field: -1})
