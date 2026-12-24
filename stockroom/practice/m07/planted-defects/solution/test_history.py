# practice/m07/planted-defects/solution/test_history.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.database import SqliteHistory

FRIDAY = date(2027, 1, 15)
SATURDAY = date(2027, 1, 16)


@pytest.fixture
def history():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteHistory(connection)


def test_history_remembers_an_alert(history):
    assert not history.was_sent("CAB-001", FRIDAY)
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", FRIDAY)


def test_an_alert_counts_only_for_its_day(history):
    history.record("CAB-001", FRIDAY)
    assert not history.was_sent("CAB-001", SATURDAY)


def test_an_alert_counts_only_for_its_product(history):
    history.record("CAB-001", FRIDAY)
    assert not history.was_sent("MOU-001", FRIDAY)


def test_recording_twice_changes_nothing(history):
    history.record("CAB-001", FRIDAY)
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", FRIDAY)
