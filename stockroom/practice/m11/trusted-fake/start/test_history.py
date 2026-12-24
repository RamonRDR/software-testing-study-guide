# practice/m11/trusted-fake/start/test_history.py
from datetime import date

import pytest

FRIDAY = date(2027, 1, 15)


class FakeHistory:
    """The history of alerts for fast tests, without a database."""

    def __init__(self):
        self.days = {}

    def was_sent(self, sku, day):
        return self.days.get(sku) == day

    def record(self, sku, day):
        self.days[sku] = day


@pytest.fixture
def history():
    return FakeHistory()


def test_a_recorded_alert_was_sent(history):
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", FRIDAY)
