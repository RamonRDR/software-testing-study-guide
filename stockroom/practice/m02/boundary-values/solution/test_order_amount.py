# practice/m02/boundary-values/solution/test_order_amount.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

MOUSE = Product("MOU-001", "Mouse", quantity=6, reorder_point=2)


def decide(amount):
    return decide_order(MOUSE, amount, paid=True, backorder_allowed=False)


def test_an_order_for_zero_units_is_refused():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        decide(0)


def test_an_order_for_one_unit_ships():
    assert decide(1) == "ship"


def test_an_order_for_the_whole_stock_ships():
    assert decide(6) == "ship"


def test_an_order_for_one_unit_above_the_stock_is_rejected():
    assert decide(7) == "reject"
