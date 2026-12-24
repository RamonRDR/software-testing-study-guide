# practice/m05/contract-between-layers/example/test_history_contract.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.database import SqliteHistory

FRIDAY = date(2027, 1, 15)
SATURDAY = date(2027, 1, 16)


class FakeHistory:
    # Wrong on purpose: it forgets the day.
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return sku in self.sent

    def record(self, sku, day):
        self.sent.add(sku)


@pytest.fixture(params=["fake", "sqlite"])
def history(request):
    if request.param == "fake":
        yield FakeHistory()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteHistory(connection)


def test_recorded_alert_was_sent(history):
    history.record("CAB-001", FRIDAY)
    sent = history.was_sent("CAB-001", FRIDAY)
    assert sent is True


def test_alert_counts_only_for_its_day(history):
    history.record("CAB-001", FRIDAY)
    sent = history.was_sent("CAB-001", SATURDAY)
    assert sent is False
