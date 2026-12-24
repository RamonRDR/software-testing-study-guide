# practice/m02/parametrization/solution/test_days_left.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("daily_use", "days"), [
    pytest.param(5, 2, id="whole days"),
    pytest.param(4, 2.5, id="fraction of a day"),
    pytest.param(0.5, 20, id="less than one unit a day"),
])
def test_days_left(daily_use, days):
    assert days_left(CABLE, daily_use) == days
