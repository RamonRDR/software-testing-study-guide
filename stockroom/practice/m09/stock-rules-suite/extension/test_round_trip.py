# practice/m09/stock-rules-suite/extension/test_round_trip.py
from stockroom.rules import Product, receive, remove


def test_removing_what_was_received_returns_the_same_product():
    for stock in range(4):
        product = Product("CAB-001", "USB cable", stock, reorder_point=4)
        for amount in range(1, 6):
            assert remove(receive(product, amount), amount) == product
