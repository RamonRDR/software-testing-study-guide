import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("daily_use", "days"), [(4, 2.5), (3, 3.3333333), (0.1, 100)])
def test_days_left(daily_use, days):
    assert days_left(CABLE, daily_use) == pytest.approx(days)


@pytest.mark.parametrize("daily_use", [0, -1, float("nan")])
def test_daily_use_must_be_positive(daily_use):
    with pytest.raises(ValueError, match="daily_use must be greater than 0"):
        days_left(CABLE, daily_use)


@pytest.mark.parametrize("daily_use", ["2", None, True])
def test_daily_use_must_be_a_number(daily_use):
    with pytest.raises(TypeError, match="daily_use must be a number"):
        days_left(CABLE, daily_use)
