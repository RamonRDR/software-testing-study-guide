# practice/m02/equivalence-partitions/start/test_days_left.py
from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_one_unit_a_day():
    assert days_left(CABLE, 1) == 10


def test_two_units_a_day():
    assert days_left(CABLE, 2) == 5


def test_five_units_a_day():
    assert days_left(CABLE, 5) == 2
