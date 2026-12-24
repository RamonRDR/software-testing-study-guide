# practice/m05/reliable-integration/solution/test_alerts.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock

FRIDAY = date(2027, 1, 15)
SATURDAY = date(2027, 1, 16)


@pytest.fixture
def history():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteHistory(connection)


@pytest.fixture
def stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


@pytest.fixture
def messages():
    return []


@pytest.fixture
def send(messages):
    return lambda subject, text: messages.append((subject, text))


def test_alert_is_not_repeated_on_the_same_day(stock, history, send, messages):
    assert notify(stock, send, history, FRIDAY) == ["MOU-001"]
    assert notify(stock, send, history, FRIDAY) == []
    assert messages == [("Products to restock: 1", "MOU-001")]


def test_alert_is_sent_again_on_the_next_day(stock, history, send):
    notify(stock, send, history, FRIDAY)
    assert notify(stock, send, history, SATURDAY) == ["MOU-001"]
