# practice/m00/test-layout/example/remove_checks.py
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
