# practice/m09/restock-alerts-doubles/start/test_alerts.py
from datetime import date
from unittest.mock import ANY, Mock

from stockroom import alerts

FRIDAY = date(2027, 1, 15)


def make_mocks():
    stock = Mock()
    stock.to_restock.return_value = ["MOU-001"]
    history = Mock()
    history.was_sent.return_value = False
    return stock, Mock(), history


def test_notify_calls_everything():
    stock, send, history = make_mocks()
    alerts.notify(stock, send, history, FRIDAY)
    stock.to_restock.assert_called_with()
    history.was_sent.assert_called_with("MOU-001", FRIDAY)
    send.assert_called_with(ANY, "MOU-001")
    history.record.assert_called_with("MOU-001", FRIDAY)


def test_notify_catches_the_error():
    stock, send, history = make_mocks()
    send.side_effect = TimeoutError
    alerts.notify(stock, send, history, FRIDAY)
    send.assert_called()


def test_daily_alert(monkeypatch):
    stock, send, history = make_mocks()
    notify = Mock()
    monkeypatch.setattr(alerts, "notify", notify)
    alerts.daily_alert(stock, history)
    notify.assert_called_once()
