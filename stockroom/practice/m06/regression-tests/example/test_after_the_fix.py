# practice/m06/regression-tests/example/test_after_the_fix.py
from datetime import date, timedelta


def delivery_day(today):
    """Two days after the order. A weekend moves it to Monday."""
    day = today + timedelta(days=2)
    while day.weekday() >= 5:
        day += timedelta(days=1)
    return day


def test_order_on_friday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 15)) == date(2027, 1, 18)


def test_order_on_thursday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 14)) == date(2027, 1, 18)
