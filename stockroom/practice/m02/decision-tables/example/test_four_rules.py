# practice/m02/decision-tables/example/test_four_rules.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "decision"), [
    pytest.param(10, True, True, "ship", id="enough, paid"),
    pytest.param(10, False, True, "hold", id="enough, unpaid"),
    pytest.param(11, True, True, "backorder", id="short, backorder allowed"),
    pytest.param(11, True, False, "reject", id="short, no backorder"),
])
def test_decision(amount, paid, backorder_allowed, decision):
    assert decide_order(CABLE, amount, paid=paid,
                        backorder_allowed=backorder_allowed) == decision
