# practice/m02/invariants-and-properties/start/test_round_trip.py
from stockroom.rules import Product, receive, remove


def test_receive_then_remove_gives_the_same_product():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(receive(cable, 1), 1) == cable
