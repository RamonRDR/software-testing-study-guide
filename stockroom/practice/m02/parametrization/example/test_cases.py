# practice/m02/parametrization/example/test_cases.py
import pytest

from stockroom.rules import Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


# The same two expectations are wrong on purpose.
@pytest.mark.parametrize(("amount", "left"), [
    pytest.param(1, 9, id="one unit"),
    pytest.param(3, 8, id="part of the stock"),
    pytest.param(10, 1, id="whole stock"),
])
def test_remove_leaves_the_rest(amount, left):
    assert remove(CABLE, amount).quantity == left
