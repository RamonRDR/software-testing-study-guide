# practice/m01/test-names/example/test_vague.py
from stockroom.rules import Product, needs_restock


def test_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True


def test_needs_restock_2():
    cable = Product("CAB-001", "USB cable", quantity=5, reorder_point=4)
    assert needs_restock(cable) is False
