# practice/m09/validation-negative-cases/start/test_product_form.py
import pytest

from stockroom.rules import Product


@pytest.mark.parametrize(("sku", "name", "quantity", "reorder_point"), [
    ("CAB001", "USB cable", 10, 4),
    ("", "", 10, 4),
    ("cab-001", "USB cable", -5, -4),
    ("CAB-001", None, "10", 4),
])
def test_bad_products_are_refused(sku, name, quantity, reorder_point):
    with pytest.raises(Exception):
        Product(sku, name, quantity, reorder_point)


def test_good_product():
    assert Product("CAB-001", "USB cable", 10, 4)
