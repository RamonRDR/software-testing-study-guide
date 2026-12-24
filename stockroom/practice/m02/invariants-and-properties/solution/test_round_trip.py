# practice/m02/invariants-and-properties/solution/test_round_trip.py
from stockroom.rules import Product, receive, remove


def test_receive_then_remove_gives_the_same_product():
    for quantity in range(0, 21):
        for amount in range(1, 21):
            cable = Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)
            back = remove(receive(cable, amount), amount)
            assert back == cable, f"{quantity} in stock, {amount} received"


def test_receive_adds_the_exact_amount():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(cable, 5).quantity == 15
