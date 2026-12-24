# practice/m09/restock-alerts-doubles/solution/test_daily_alert.py
from datetime import date
from unittest.mock import Mock, patch

import pytest

from stockroom import alerts

FRIDAY = date(2027, 1, 15)


@pytest.fixture
def send_mail(monkeypatch):
    clock = Mock()
    clock.today.return_value = FRIDAY
    monkeypatch.setattr(alerts, "date", clock)
    with patch("stockroom.alerts.send_mail", autospec=True) as double:
        yield double


def test_the_configured_buyer_receives_the_mail(stock, history, send_mail, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    alerts.daily_alert(stock, history)
    send_mail.assert_called_once_with(
        "ana@example.com", "Products to restock: 2", "KEY-001\nMOU-001")


def test_without_configuration_the_default_buyer_receives_it(
        stock, history, send_mail, monkeypatch):
    monkeypatch.delenv("STOCKROOM_BUYER", raising=False)
    alerts.daily_alert(stock, history)
    send_mail.assert_called_once_with(
        "buyer@example.com", "Products to restock: 2", "KEY-001\nMOU-001")


def test_the_alert_belongs_to_the_day_of_the_clock(stock, history, send_mail):
    alerts.daily_alert(stock, history)
    assert history.was_sent("MOU-001", FRIDAY)
    assert alerts.daily_alert(stock, history) == []
