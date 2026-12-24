# practice/m01/selecting-tests/example/test_receive.py
from stockroom.rules import Product, receive


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def test_receive_keeps_the_original():
    cable = make_cable()
    receive(cable, 5)
    assert cable.quantity == 10
