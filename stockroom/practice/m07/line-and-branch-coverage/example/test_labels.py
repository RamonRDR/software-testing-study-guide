# practice/m07/line-and-branch-coverage/example/test_labels.py
from stockroom.labels import label
from stockroom.rules import Product


def cable(quantity):
    return Product("CAB-001", "USB cable with two metres", quantity=quantity, reorder_point=4)


def test_box_label_shows_the_units():
    assert label(cable(10), f=1) == "001 USB CABLE WITH TWO . x10"


def test_empty_shelf_is_marked():
    assert label(cable(0)) == "001 OUT USB CABLE WITH TWO ."


def test_low_stock_is_marked():
    assert label(cable(4)) == "001 * USB CABLE WITH TWO ."
