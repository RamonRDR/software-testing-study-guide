# practice/m04/controlling-time/example/test_time.py
from datetime import date
from unittest.mock import Mock

from stockroom import alerts
from stockroom.references import new_reference
from stockroom.rules import Product
from stockroom.stock import Stock


class FixedChoice:
    def __init__(self, number):
        self.number = number

    def randrange(self, stop):
        return self.number


def test_reference_joins_the_day_and_the_number():
    reference = new_reference(lambda: date(2026, 1, 1), FixedChoice(4271))
    assert reference == "ORD-20260101-4271"


def test_the_alert_is_recorded_on_the_day_of_the_clock(monkeypatch):
    clock = Mock()
    clock.today.return_value = date(2026, 1, 15)
    monkeypatch.setattr(alerts, "date", clock)
    monkeypatch.setattr(alerts, "send_mail", Mock())
    history = Mock()
    history.was_sent.return_value = False
    mouse = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
    alerts.daily_alert(Stock([mouse]), history)
    history.record.assert_called_once_with("MOU-001", date(2026, 1, 15))
