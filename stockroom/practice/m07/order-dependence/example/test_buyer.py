# practice/m07/order-dependence/example/test_buyer.py
import os

import pytest

from stockroom import alerts
from stockroom.rules import Product
from stockroom.stock import Stock


class NoHistory:
    def was_sent(self, sku, day):
        return False

    def record(self, sku, day):
        pass


@pytest.fixture
def send_alert(monkeypatch):
    """Return a function that sends the alert and returns recipient and subject."""
    mails = []
    monkeypatch.setattr(alerts, "send_mail", lambda *mail: mails.append(mail))

    def send_alert():
        mouse = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
        alerts.daily_alert(Stock([mouse]), NoHistory())
        return mails[-1][:2]
    return send_alert


def test_default_buyer(send_alert):
    assert send_alert()[0] == "buyer@example.com"


def test_other_buyer(send_alert):
    os.environ["STOCKROOM_BUYER"] = "ana@example.com"
    assert send_alert()[0] == "ana@example.com"


def test_subject(send_alert):
    assert send_alert()[1] == "Products to restock: 1"
