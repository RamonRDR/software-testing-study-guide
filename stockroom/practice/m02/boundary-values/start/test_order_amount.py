# practice/m02/boundary-values/start/test_order_amount.py
from stockroom.orders import decide_order
from stockroom.rules import Product

MOUSE = Product("MOU-001", "Mouse", quantity=6, reorder_point=2)


def decide(amount):
    return decide_order(MOUSE, amount, paid=True, backorder_allowed=False)


def test_a_small_order_ships():
    assert decide(3) == "ship"


def test_a_large_order_is_rejected():
    assert decide(20) == "reject"
