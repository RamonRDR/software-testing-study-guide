# practice/m05/reliable-integration/start/test_alerts.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.alerts import daily_alert
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture(scope="module")
def history():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteHistory(connection)


@pytest.fixture
def stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


def test_alert_is_recorded(stock, history):
    daily_alert(stock, history)
    assert history.was_sent("MOU-001", date.today())


def test_alert_is_not_repeated(stock, history):
    assert daily_alert(stock, history) == []
