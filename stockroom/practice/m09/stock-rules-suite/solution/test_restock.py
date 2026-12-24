# practice/m09/stock-rules-suite/solution/test_restock.py
from stockroom.rules import Product, needs_restock


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_one_unit_below_the_reorder_point_needs_restock():
    assert needs_restock(cable(3))


def test_the_reorder_point_itself_needs_restock():
    assert needs_restock(cable(4))


def test_one_unit_above_the_reorder_point_does_not_need_restock():
    assert not needs_restock(cable(5))
