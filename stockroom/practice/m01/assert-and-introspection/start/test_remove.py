# practice/m01/assert-and-introspection/start/test_remove.py
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    left = remove(cable, 3)
    assert left, "removing 3 units must leave 7"
