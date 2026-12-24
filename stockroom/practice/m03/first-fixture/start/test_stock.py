# practice/m03/first-fixture/start/test_stock.py
from stockroom.orders import decide_order
from stockroom.rules import Product
from stockroom.stock import Stock


def test_receive_adds_units():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_takes_units():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7


def test_order_for_all_ten_units_ships():
    stock = Stock([Product("CAB-001", "USB cable", quantity=12, reorder_point=4)])
    cable = stock.get("CAB-001")
    assert decide_order(cable, 10, paid=True, backorder_allowed=False) == "ship"
