# practice/m02/parametrization/start/test_days_left.py
from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_whole_days():
    assert days_left(CABLE, 5) == 2


def test_fraction_of_a_day():
    assert days_left(CABLE, 4) == 2.5


def test_fraction_of_a_day():
    assert days_left(CABLE, 0.5) == 20
