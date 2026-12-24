# practice/m04/where-to-patch/example/test_where.py
from unittest.mock import patch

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


@pytest.fixture(autouse=True)
def no_mail_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)


def test_patch_where_the_function_is_defined():
    with patch("stockroom.mail.send_mail") as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once()


def test_patch_where_the_name_is_used():
    with patch("stockroom.alerts.send_mail") as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once()
