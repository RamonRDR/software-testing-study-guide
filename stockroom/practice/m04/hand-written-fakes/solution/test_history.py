# practice/m04/hand-written-fakes/solution/test_history.py
from datetime import date

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock

THURSDAY = date(2026, 1, 15)
FRIDAY = date(2026, 1, 16)


def make_stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.sent

    def record(self, sku, day):
        self.sent.add((sku, day))


def ignore(subject, text):
    pass


def test_the_same_product_is_not_sent_twice_on_one_day():
    history = FakeHistory()
    assert notify(make_stock(), ignore, history, THURSDAY) == ["MOU-001"]
    assert notify(make_stock(), ignore, history, THURSDAY) == []


def test_the_product_is_sent_again_on_the_next_day():
    history = FakeHistory()
    assert notify(make_stock(), ignore, history, THURSDAY) == ["MOU-001"]
    assert notify(make_stock(), ignore, history, FRIDAY) == ["MOU-001"]
