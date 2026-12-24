# practice/m07/what-coverage-misses/example/test_forecast.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_days_left():
    assert days_left(CABLE, 5) == 2


def test_daily_use_must_be_positive():
    with pytest.raises(ValueError, match="greater than 0"):
        days_left(CABLE, 0)


def test_daily_use_must_be_a_number():
    with pytest.raises(TypeError, match="must be a number"):
        days_left(CABLE, "5")
