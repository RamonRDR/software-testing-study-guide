# practice/m02/decision-tables/start/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "decision"), [
    # Start from one order and change one condition at a time.
    pytest.param(10, True, True, "ship", id="starting order"),
    pytest.param(10, False, True, "hold", id="not paid"),
    pytest.param(10, True, False, "ship", id="no backorder"),
    pytest.param(11, True, True, "backorder", id="not enough stock"),
])
def test_decision(amount, paid, backorder_allowed, decision):
    assert decide_order(CABLE, amount, paid=paid,
                        backorder_allowed=backorder_allowed) == decision
