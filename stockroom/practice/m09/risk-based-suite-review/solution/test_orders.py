# practice/m09/risk-based-suite-review/solution/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "decision"), [
    pytest.param(10, True, "ship", id="paid, all the units"),
    pytest.param(10, False, "hold", id="unpaid"),
    pytest.param(11, True, "reject", id="one unit too many"),
])
def test_decision(amount, paid, decision):
    assert decide_order(CABLE, amount, paid=paid, backorder_allowed=False) == decision
