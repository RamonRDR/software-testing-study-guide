# practice/m06/regression-tests/solution/test_alert_reports.py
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


def make_stock():
    return Stock([Product("KEY-001", "Keyboard", quantity=1, reorder_point=2)])


def working_send(subject, text):
    pass


def broken_send(subject, text):
    raise ConnectionRefusedError("server is down")


def test_a_product_still_low_has_an_alert_on_the_next_day(history):
    notify(make_stock(), working_send, history, FRIDAY)
    assert notify(make_stock(), working_send, history, SATURDAY) == ["KEY-001"]


def test_a_failed_alert_is_sent_when_the_server_comes_back(history):
    notify(make_stock(), broken_send, history, FRIDAY)
    assert notify(make_stock(), working_send, history, FRIDAY) == ["KEY-001"]
