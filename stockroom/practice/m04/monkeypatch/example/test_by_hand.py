# practice/m04/monkeypatch/example/test_by_hand.py
import os

import pytest

from stockroom import alerts
from stockroom.rules import Product
from stockroom.stock import Stock


def make_stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


class NothingSent:
    def was_sent(self, sku, day):
        return False

    def record(self, sku, day):
        pass


@pytest.fixture
def mails(monkeypatch):
    sent = []

    def send_mail(recipient, subject, text):
        sent.append(recipient)

    monkeypatch.setattr(alerts, "send_mail", send_mail)
    return sent


def test_the_configured_buyer_receives_the_alert(mails):
    os.environ["STOCKROOM_BUYER"] = "ana@example.com"
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]


def test_without_configuration_the_default_buyer_receives_it(mails):
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["buyer@example.com"]
