# practice/m09/validation-negative-cases/solution/test_product.py
import pytest

from stockroom.rules import Product


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


def test_a_valid_product_keeps_the_four_values():
    product = make_product()
    assert (product.sku, product.name) == ("CAB-001", "USB cable")
    assert (product.quantity, product.reorder_point) == (10, 4)


@pytest.mark.parametrize(("field", "value"), [
    pytest.param("sku", "AAA-000", id="first letters and digits"),
    pytest.param("sku", "ZZZ-999", id="last letters and digits"),
    pytest.param("name", "X", id="name with one letter"),
    pytest.param("name", "Cabo único 2 m", id="name with accents and digits"),
    pytest.param("quantity", 0, id="no units"),
    pytest.param("reorder_point", 0, id="reorder point zero"),
])
def test_an_extreme_valid_value_is_accepted(field, value):
    assert getattr(make_product(**{field: value}), field) == value


@pytest.mark.parametrize("sku", [
    pytest.param("", id="empty"),
    pytest.param("cab-001", id="lowercase"),
    pytest.param("CAB001", id="no hyphen"),
    pytest.param("CA-001", id="two letters"),
    pytest.param("CABX-001", id="four letters"),
    pytest.param("CAB-01", id="two digits"),
    pytest.param("CAB-0011", id="four digits"),
    pytest.param("CAB-001 ", id="space at the end"),
    pytest.param(" CAB-001", id="space at the start"),
])
def test_a_sku_with_another_format_is_refused(sku):
    with pytest.raises(ValueError, match="sku must look like ABC-123"):
        make_product(sku=sku)


@pytest.mark.parametrize("name", [
    pytest.param("", id="empty"),
    pytest.param("   ", id="only spaces"),
])
def test_a_name_without_letters_is_refused(name):
    with pytest.raises(ValueError, match="name must not be empty"):
        make_product(name=name)


@pytest.mark.parametrize("field", ["sku", "name"])
@pytest.mark.parametrize("value", [
    pytest.param(None, id="missing"),
    pytest.param(123, id="number"),
])
def test_a_text_field_with_another_type_is_refused(field, value):
    with pytest.raises(TypeError, match=f"{field} must be text"):
        make_product(**{field: value})


@pytest.mark.parametrize("field", ["quantity", "reorder_point"])
def test_a_negative_number_is_refused(field):
    with pytest.raises(ValueError, match=f"{field} must be at least 0"):
        make_product(**{field: -1})


@pytest.mark.parametrize("field", ["quantity", "reorder_point"])
@pytest.mark.parametrize("value", [
    pytest.param(None, id="missing"),
    pytest.param("10", id="text"),
    pytest.param(2.5, id="fraction"),
    pytest.param(True, id="yes or no"),
])
def test_a_number_with_another_type_is_refused(field, value):
    with pytest.raises(TypeError, match=f"{field} must be a whole number"):
        make_product(**{field: value})
