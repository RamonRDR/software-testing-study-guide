# practice/m11/trusted-fake/solution/test_history.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.database import SqliteHistory

THURSDAY = date(2027, 1, 14)
FRIDAY = date(2027, 1, 15)
SATURDAY = date(2027, 1, 16)


class FakeHistory:
    """The history of alerts for fast tests, without a database."""

    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.sent

    def record(self, sku, day):
        self.sent.add((sku, day))


@pytest.fixture(params=["fake", "sqlite"])
def history(request):
    if request.param == "fake":
        yield FakeHistory()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteHistory(connection)


def test_an_alert_counts_only_for_its_day(history):
    history.record("CAB-001", FRIDAY)
    sent = [history.was_sent("CAB-001", day) for day in (THURSDAY, FRIDAY, SATURDAY)]
    assert sent == [False, True, False]


def test_a_new_alert_does_not_erase_the_one_before(history):
    history.record("CAB-001", THURSDAY)
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", THURSDAY)


def test_an_alert_counts_only_for_its_sku(history):
    history.record("CAB-001", FRIDAY)
    assert not history.was_sent("CAB-002", FRIDAY)


def test_the_same_alert_can_be_recorded_twice(history):
    history.record("CAB-001", FRIDAY)
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", FRIDAY)
