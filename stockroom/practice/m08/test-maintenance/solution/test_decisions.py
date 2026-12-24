# practice/m08/test-maintenance/solution/test_decisions.py
from stockroom.orders import decide_order
from stockroom.rules import Product


def decide(amount, paid=True, backorder_allowed=False):
    """Decide an order for a cable with 10 units in stock."""
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    return decide_order(cable, amount, paid=paid, backorder_allowed=backorder_allowed)


def test_a_paid_order_ships():
    assert decide(3) == "ship"


def test_an_order_can_take_the_whole_stock():
    assert decide(10) == "ship"


def test_an_unpaid_order_is_held():
    assert decide(3, paid=False) == "hold"


def test_an_order_above_the_stock_can_wait():
    assert decide(11, backorder_allowed=True) == "backorder"


def test_an_order_above_the_stock_is_rejected():
    assert decide(11) == "reject"
