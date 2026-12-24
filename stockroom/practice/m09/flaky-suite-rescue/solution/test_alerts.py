# practice/m09/flaky-suite-rescue/solution/test_alerts.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock

FRIDAY = date(2027, 1, 15)


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.fixture
def history():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteHistory(connection)


@pytest.fixture
def messages():
    return []


@pytest.fixture
def send(messages):
    def send(subject, text):
        messages.append(text)
    return send


def broken_send(subject, text):
    raise ConnectionRefusedError("server is down")


def test_a_delivery_takes_the_mouse_off_the_list(stock):
    stock.receive("MOU-001", 5)
    assert stock.to_restock() == ["KEY-001"]


def test_a_failed_alert_is_not_in_the_history(stock, history):
    notify(stock, broken_send, history, FRIDAY)
    assert not history.was_sent("KEY-001", FRIDAY)


def test_the_message_has_the_low_products(stock, history, messages, send):
    notify(stock, send, history, FRIDAY)
    assert messages == ["KEY-001\nMOU-001"]


def test_the_second_alert_of_the_day_sends_nothing(stock, history, messages, send):
    notify(stock, send, history, FRIDAY)
    messages.clear()
    assert notify(stock, send, history, FRIDAY) == []
    assert messages == []
