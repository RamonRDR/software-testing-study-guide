# practice/m02/negative-cases/solution/test_product.py
import pytest

from stockroom.rules import Product


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


@pytest.mark.parametrize(("changes", "message"), [
    pytest.param({"sku": "cab-001"}, "sku must look like ABC-123", id="lowercase sku"),
    pytest.param({"name": "   "}, "name must not be empty", id="name with only spaces"),
    pytest.param({"quantity": -1}, "quantity must be at least 0", id="negative quantity"),
    pytest.param({"reorder_point": -1}, "reorder_point must be at least 0",
                 id="negative reorder point"),
])
def test_one_invalid_field_is_refused(changes, message):
    with pytest.raises(ValueError, match=message):
        make_product(**changes)


def test_the_valid_product_is_accepted():
    assert make_product().sku == "CAB-001"
