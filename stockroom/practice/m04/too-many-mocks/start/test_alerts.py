# practice/m04/too-many-mocks/start/test_alerts.py
from datetime import date
from unittest.mock import Mock

from stockroom.alerts import notify

DAY = date(2026, 1, 15)


def test_notify():
    stock = Mock()
    stock.to_restock.return_value = ["MOU-001"]
    history = Mock()
    history.was_sent.return_value = False
    send = Mock()
    notify(stock, send, history, DAY)
    stock.to_restock.assert_called_once_with()
    history.was_sent.assert_called_once_with("MOU-001", DAY)
    send.assert_called_once()
    history.record.assert_called_once_with("MOU-001", DAY)
