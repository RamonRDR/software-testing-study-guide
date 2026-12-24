# practice/m04/kinds-of-doubles/example/test_kinds.py
from datetime import date
from unittest.mock import Mock

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock

DAY = date(2026, 1, 15)


def make_stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


class NothingSent:
    def was_sent(self, sku, day):
        return False

    def record(self, sku, day):
        pass


class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return sku in self.sent

    def record(self, sku, day):
        self.sent.add(sku)


def ignore(subject, text):
    pass


def test_stub_a_product_without_alert_is_included():
    assert notify(make_stock(), ignore, NothingSent(), DAY) == ["MOU-001"]


def test_spy_the_message_lists_the_product():
    messages = []

    def send(subject, text):
        messages.append((subject, text))

    notify(make_stock(), send, NothingSent(), DAY)
    assert messages == [("Products to restock: 1", "MOU-001")]


def test_fake_the_second_alert_of_the_day_is_empty():
    history = FakeHistory()
    notify(make_stock(), ignore, history, DAY)
    assert notify(make_stock(), ignore, history, DAY) == []


def test_mock_the_message_is_sent_once():
    send = Mock()
    notify(make_stock(), send, NothingSent(), DAY)
    send.assert_called_once_with("Products to restock: 1", "MOU-001")
