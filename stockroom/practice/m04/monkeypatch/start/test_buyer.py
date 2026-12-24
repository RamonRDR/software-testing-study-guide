# practice/m04/monkeypatch/start/test_buyer.py
import os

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


def test_without_configuration_the_default_buyer_receives_it():
    mails = []
    alerts.send_mail = lambda recipient, subject, text: mails.append(recipient)
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["buyer@example.com"]


def test_the_configured_buyer_receives_the_alert():
    mails = []
    alerts.send_mail = lambda recipient, subject, text: mails.append(recipient)
    os.environ["STOCKROOM_BUYER"] = "ana@example.com"
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]
