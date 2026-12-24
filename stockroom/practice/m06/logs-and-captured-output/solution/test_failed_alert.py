# practice/m06/logs-and-captured-output/solution/test_failed_alert.py
import logging
from datetime import date

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock

FRIDAY = date(2027, 1, 15)


class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.sent

    def record(self, sku, day):
        self.sent.add((sku, day))


def make_stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


def broken_send(subject, text):
    raise ConnectionRefusedError("server is down")


def test_a_failed_alert_returns_no_sku():
    assert notify(make_stock(), broken_send, FakeHistory(), FRIDAY) == []


def test_a_failed_alert_is_logged_as_an_error(caplog):
    notify(make_stock(), broken_send, FakeHistory(), FRIDAY)
    [record] = caplog.records
    assert record.levelno == logging.ERROR
    assert "MOU-001" in record.getMessage()
    assert "server is down" in record.getMessage()
