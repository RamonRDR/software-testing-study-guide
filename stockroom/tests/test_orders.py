import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "decision"), [
    (10, True, True, "ship"),
    (10, True, False, "ship"),
    (10, False, True, "hold"),
    (10, False, False, "hold"),
    (11, True, True, "backorder"),
    (11, False, True, "backorder"),
    (11, True, False, "reject"),
    (11, False, False, "reject"),
])
def test_decision_for_each_combination(amount, paid, backorder_allowed, decision):
    assert decide_order(CABLE, amount, paid=paid, backorder_allowed=backorder_allowed) == decision


def test_amount_must_be_positive():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        decide_order(CABLE, 0, paid=True, backorder_allowed=True)
