# practice/m07/what-coverage-misses/start/test_orders.py
from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_paid_order_ships():
    assert decide_order(CABLE, 3, paid=True, backorder_allowed=False) == "ship"


def test_order_above_the_stock_waits():
    assert decide_order(CABLE, 11, paid=True, backorder_allowed=True) == "backorder"
