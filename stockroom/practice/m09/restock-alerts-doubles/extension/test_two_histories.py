# practice/m09/restock-alerts-doubles/extension/test_two_histories.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.database import SqliteHistory

THURSDAY = date(2027, 1, 14)
FRIDAY = date(2027, 1, 15)


class FakeHistory:
    def __init__(self):
        self.alerts = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.alerts

    def record(self, sku, day):
        self.alerts.add((sku, day))


@pytest.fixture(params=["fake", "sqlite"])
def history(request):
    if request.param == "fake":
        yield FakeHistory()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteHistory(connection)


def test_an_alert_counts_for_one_product_and_one_day(history):
    history.record("MOU-001", FRIDAY)
    assert history.was_sent("MOU-001", FRIDAY)
    assert not history.was_sent("MOU-001", THURSDAY)
    assert not history.was_sent("CAB-001", FRIDAY)


def test_recording_twice_changes_nothing(history):
    history.record("MOU-001", FRIDAY)
    history.record("MOU-001", FRIDAY)
    assert history.was_sent("MOU-001", FRIDAY)
