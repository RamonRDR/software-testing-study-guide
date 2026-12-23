# practice/m00/first-test/example/test_receive.py
from stockroom.rules import Product, receive


def test_receive_adds_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(cable, 5).quantity == 15
