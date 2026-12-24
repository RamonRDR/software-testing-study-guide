# practice/m09/restock-alerts-doubles/solution/conftest.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


class FakeHistory:
    """Remember the alerts in memory, by product and day, as SqliteHistory does."""

    def __init__(self):
        self.alerts = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.alerts

    def record(self, sku, day):
        self.alerts.add((sku, day))


@pytest.fixture
def history():
    return FakeHistory()


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
