# practice/m08/tdd-cycle/solution/test_boxes.py
from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_above_the_reorder_point_needs_no_order():
    assert boxes_to_order(cable(5), target=20, box=10) == 0


def test_empty_stock_needs_the_whole_target():
    assert boxes_to_order(cable(0), target=20, box=10) == 2


def test_units_in_stock_are_not_ordered_again():
    assert boxes_to_order(cable(4), target=20, box=4) == 4


def test_part_of_a_box_needs_a_whole_box():
    assert boxes_to_order(cable(4), target=20, box=10) == 2
