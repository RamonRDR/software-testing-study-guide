# practice/m01/test-names/solution/test_remove.py
from stockroom.rules import Product, remove


def test_remove_can_empty_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0


def test_remove_takes_the_amount_from_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
