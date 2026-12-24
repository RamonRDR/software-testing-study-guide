# practice/m08/test-maintenance/example/test_after.py
from stockroom.rules import Product, receive


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_received_units_are_added():
    assert receive(cable(10), 5).quantity == 15
