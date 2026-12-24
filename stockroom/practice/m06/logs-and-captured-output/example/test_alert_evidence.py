# practice/m06/logs-and-captured-output/example/test_alert_evidence.py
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


def send(subject, text):
    print(f"calling the mail server: {subject}")
    raise ConnectionRefusedError("server is down")


def test_a_low_product_is_sent():
    skus = notify(make_stock(), send, FakeHistory(), FRIDAY)
    # Wrong on purpose: send always fails, and the lesson uses this failure.
    assert skus == ["MOU-001"]
