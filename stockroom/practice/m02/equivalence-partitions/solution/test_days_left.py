# practice/m02/equivalence-partitions/solution/test_days_left.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_whole_number_of_days():
    assert days_left(CABLE, 5) == 2


def test_fraction_of_a_day():
    assert days_left(CABLE, 4) == 2.5


def test_daily_use_that_is_not_positive_is_refused():
    with pytest.raises(ValueError, match="daily_use must be greater than 0"):
        days_left(CABLE, -1)


def test_daily_use_that_is_not_a_number_is_refused():
    with pytest.raises(TypeError, match="daily_use must be a number"):
        days_left(CABLE, "2")
