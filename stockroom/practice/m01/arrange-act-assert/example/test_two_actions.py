# practice/m01/arrange-act-assert/example/test_two_actions.py
from stockroom.rules import Product
from stockroom.stock import Stock

# Every expectation is one unit too high on purpose.


def make_stock():
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_and_remove():
    stock = make_stock()
    stock.receive("CAB-001", 5)
    cable = stock.get("CAB-001")
    assert cable.quantity == 16
    stock.remove("CAB-001", 3)
    cable = stock.get("CAB-001")
    assert cable.quantity == 13


def test_receive_adds_units():
    stock = make_stock()

    stock.receive("CAB-001", 5)

    cable = stock.get("CAB-001")
    assert cable.quantity == 16


def test_remove_takes_units():
    stock = make_stock()

    stock.remove("CAB-001", 3)

    cable = stock.get("CAB-001")
    assert cable.quantity == 8
