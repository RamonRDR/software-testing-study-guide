# practice/m04/mock-objects/example/test_calls.py
from datetime import date
from unittest.mock import Mock

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock

DAY = date(2026, 1, 15)


def make_stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


def test_the_message_is_sent_and_recorded():
    send = Mock()
    history = Mock()
    history.was_sent.return_value = False
    notify(make_stock(), send, history, DAY)
    send.assert_called_once_with("Products to restock: 1", "MOU-001")
    history.record.assert_called_once_with("MOU-001", DAY)


def test_nothing_is_sent_twice_on_one_day():
    send = Mock()
    history = Mock()
    history.was_sent.return_value = True
    notify(make_stock(), send, history, DAY)
    send.assert_not_called()
