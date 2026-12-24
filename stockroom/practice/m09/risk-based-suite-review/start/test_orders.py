# practice/m09/risk-based-suite-review/start/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize("amount", [1, 2, 3, 4, 5, 6])
def test_paid_order_ships(amount):
    assert decide_order(CABLE, amount, paid=True, backorder_allowed=False) == "ship"


def test_unpaid_order_is_held():
    assert decide_order(CABLE, 3, paid=False, backorder_allowed=False) == "hold"


def test_large_order_is_rejected():
    assert decide_order(CABLE, 500, paid=True, backorder_allowed=False) == "reject"
