# practice/m00/why-test/example/test_restock.py
from stockroom.rules import Product, needs_restock


def test_below_the_reorder_point():
    cable = Product("CAB-001", "USB cable", quantity=3, reorder_point=4)
    assert needs_restock(cable) is True


def test_at_the_reorder_point():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True
