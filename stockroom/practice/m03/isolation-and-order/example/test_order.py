# practice/m03/isolation-and-order/example/test_order.py
from stockroom.rules import Product
from stockroom.stock import Stock

STOCK = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_adds_units():
    STOCK.receive("CAB-001", 5)
    cable = STOCK.get("CAB-001")
    assert cable.quantity == 15


def test_remove_takes_units():
    STOCK.remove("CAB-001", 3)
    cable = STOCK.get("CAB-001")
    assert cable.quantity == 12
