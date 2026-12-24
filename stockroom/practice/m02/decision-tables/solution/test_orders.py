# practice/m02/decision-tables/solution/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "decision"), [
    pytest.param(10, True, True, "ship", id="enough, paid, backorder"),
    pytest.param(10, True, False, "ship", id="enough, paid, no backorder"),
    pytest.param(10, False, True, "hold", id="enough, unpaid, backorder"),
    pytest.param(10, False, False, "hold", id="enough, unpaid, no backorder"),
    pytest.param(11, True, True, "backorder", id="short, paid, backorder"),
    pytest.param(11, False, True, "backorder", id="short, unpaid, backorder"),
    pytest.param(11, True, False, "reject", id="short, paid, no backorder"),
    pytest.param(11, False, False, "reject", id="short, unpaid, no backorder"),
])
def test_decision(amount, paid, backorder_allowed, decision):
    assert decide_order(CABLE, amount, paid=paid,
                        backorder_allowed=backorder_allowed) == decision
