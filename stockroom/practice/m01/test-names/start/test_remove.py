# practice/m01/test-names/start/test_remove.py
from stockroom.rules import Product, remove


def test_remove():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0


def test_remove():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
