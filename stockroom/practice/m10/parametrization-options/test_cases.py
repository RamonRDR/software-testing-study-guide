# practice/m10/parametrization-options/test_cases.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product, needs_restock, receive, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "left"), [(1, 9), (10, 0)])
def test_remove_leaves_the_rest(amount, left):
    assert remove(CABLE, amount).quantity == left


@pytest.mark.parametrize("amount", range(1, 4))
def test_receive_then_remove_changes_nothing(amount):
    assert remove(receive(CABLE, amount), amount) == CABLE


@pytest.mark.parametrize(("quantity", "expected"), [
    pytest.param(4, True, id="at the point"),
    pytest.param(5, False, id="one above"),
])
def test_needs_restock(quantity, expected):
    assert needs_restock(Product("CAB-001", "USB cable", quantity, 4)) is expected


@pytest.mark.parametrize("amount", [0, -1], ids=["zero", "negative"])
def test_receive_refuses(amount):
    with pytest.raises(ValueError):
        receive(CABLE, amount)


@pytest.mark.parametrize("times", [
    10,
    pytest.param(10_000, marks=pytest.mark.slow),
])
def test_many_deliveries(times):
    cable = CABLE
    for _ in range(times):
        cable = receive(cable, 1)
    assert cable.quantity == 10 + times


@pytest.mark.parametrize("amount", [11, 12])
@pytest.mark.parametrize("paid", [True, False])
def test_payment_does_not_matter_without_stock(amount, paid):
    assert decide_order(CABLE, amount, paid=paid, backorder_allowed=False) == "reject"
