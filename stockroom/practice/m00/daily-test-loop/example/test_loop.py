# practice/m00/daily-test-loop/example/test_loop.py
from stockroom.rules import Product, needs_restock, receive, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def test_remove_takes_units():
    # Wrong on purpose: the lesson uses this failure.
    assert remove(make_cable(), 3).quantity == 8


def test_full_stock_does_not_need_restock():
    assert needs_restock(make_cable()) is False
