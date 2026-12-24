# practice/m08/tdd-cycle/start/test_boxes.py
from stockroom.rules import Product


def boxes_to_order(product, target, box):
    """Return the whole boxes that bring the product to at least target units."""
    return 0


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_above_the_reorder_point_needs_no_order():
    assert boxes_to_order(cable(5), target=20, box=10) == 0
