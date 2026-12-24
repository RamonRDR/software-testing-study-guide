# practice/m07/what-coverage-misses/solution/test_orders.py
from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_paid_order_ships():
    assert decide_order(CABLE, 3, paid=True, backorder_allowed=False) == "ship"


def test_order_above_the_stock_waits():
    assert decide_order(CABLE, 11, paid=True, backorder_allowed=True) == "backorder"


def test_unpaid_order_is_held():
    assert decide_order(CABLE, 3, paid=False, backorder_allowed=False) == "hold"


def test_order_above_the_stock_is_rejected_without_backorder():
    assert decide_order(CABLE, 11, paid=True, backorder_allowed=False) == "reject"


def test_order_for_the_whole_stock_ships():
    assert decide_order(CABLE, 10, paid=True, backorder_allowed=False) == "ship"
