# practice/m01/selecting-tests/example/test_remove.py
from stockroom.rules import Product, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_takes_units():
    # Wrong on purpose: the lesson uses this failure.
    assert remove(make_cable(), 3).quantity == 8


def test_keeps_the_original():
    cable = make_cable()
    remove(cable, 3)
    assert cable.quantity == 10
