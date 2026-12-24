# practice/m08/test-maintenance/example/test_before.py
from stockroom.rules import Product, receive


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_receive():
    assert receive(cable(10), 5).quantity == 15


def test_receive_other_amount():
    assert receive(cable(10), 6).quantity == 16


def test_receive_returns_a_product():
    assert isinstance(receive(cable(10), 5), Product)
