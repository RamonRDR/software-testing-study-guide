# practice/m04/dependencies-as-parameters/solution/test_alerts.py
from datetime import date

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock

DAY = date(2026, 1, 15)


def make_stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return sku in self.sent

    def record(self, sku, day):
        self.sent.add(sku)


def test_the_message_lists_the_product():
    messages = []

    def send(subject, text):
        messages.append((subject, text))

    assert notify(make_stock(), send, FakeHistory(), DAY) == ["MOU-001"]
    assert messages == [("Products to restock: 1", "MOU-001")]


def test_an_alert_that_failed_is_tried_again():
    history = FakeHistory()
    messages = []

    def broken(subject, text):
        raise ConnectionRefusedError("server is down")

    def send(subject, text):
        messages.append((subject, text))

    assert notify(make_stock(), broken, history, DAY) == []
    assert notify(make_stock(), send, history, DAY) == ["MOU-001"]
    assert messages == [("Products to restock: 1", "MOU-001")]
