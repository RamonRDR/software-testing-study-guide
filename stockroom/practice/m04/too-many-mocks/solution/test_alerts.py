# practice/m04/too-many-mocks/solution/test_alerts.py
from datetime import date

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock

DAY = date(2026, 1, 15)


class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.sent

    def record(self, sku, day):
        self.sent.add((sku, day))


def test_a_product_at_its_reorder_point_is_sent_once_a_day():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=5, reorder_point=5),
    ])
    history = FakeHistory()
    messages = []

    def send(subject, text):
        messages.append((subject, text))

    notify(stock, send, history, DAY)
    notify(stock, send, history, DAY)
    assert messages == [("Products to restock: 1", "MOU-001")]
