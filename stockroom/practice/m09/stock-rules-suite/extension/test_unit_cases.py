# practice/m09/stock-rules-suite/extension/test_unit_cases.py
import pytest

from stockroom.rules import Product, needs_restock, receive, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize("operation", [receive, remove])
def test_zero_units_are_refused(operation):
    with pytest.raises(ValueError, match="amount must be at least 1"):
        operation(CABLE, 0)


@pytest.mark.parametrize(("quantity", "expected"), [
    pytest.param(3, True, id="one below"),
    pytest.param(4, True, id="at the point"),
    pytest.param(5, False, id="one above"),
])
def test_restock_around_the_reorder_point(quantity, expected):
    product = Product("CAB-001", "USB cable", quantity, reorder_point=4)
    assert needs_restock(product) is expected
