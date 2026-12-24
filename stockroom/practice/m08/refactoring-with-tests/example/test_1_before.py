# practice/m08/refactoring-with-tests/example/test_1_before.py
from stockroom.labels import label
from stockroom.rules import Product


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_a_normal_product_has_no_mark():
    assert label(cable(5)) == "001 USB CABLE"


def test_a_low_product_has_a_star():
    assert label(cable(4)) == "001 * USB CABLE"


def test_an_empty_product_is_out():
    assert label(cable(0)) == "001 OUT USB CABLE"
