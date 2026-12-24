# practice/m06/logs-and-captured-output/example/test_alert_log.py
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


def test_a_sent_alert_is_logged(caplog):
    caplog.set_level(logging.INFO)
    notify(make_stock(), lambda subject, text: None, FakeHistory(), FRIDAY)
    [record] = caplog.records
    assert record.levelno == logging.INFO
    assert "MOU-001" in record.getMessage()
