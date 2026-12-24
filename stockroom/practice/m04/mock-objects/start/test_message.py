# practice/m04/mock-objects/start/test_message.py
from datetime import date
from unittest.mock import Mock

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock

DAY = date(2026, 1, 15)


def make_stock():
    return Stock([
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_the_low_products_are_sent():
    send = Mock()
    history = Mock()
    history.was_sent.return_value = False
    notify(make_stock(), send, history, DAY)
    assert send.called


def test_a_failed_message_is_not_recorded():
    send = Mock()
    history = Mock()
    notify(make_stock(), send, history, DAY)
    history.record.assert_not_called()
