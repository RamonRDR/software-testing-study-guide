# practice/m09/flaky-suite-rescue/start/test_alerts.py
import sqlite3
from datetime import date

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock

STOCK = Stock([
    Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
])
HISTORY = SqliteHistory(sqlite3.connect(":memory:"))
MESSAGES = []


def send(subject, text):
    MESSAGES.append(text)


def broken_send(subject, text):
    raise ConnectionRefusedError("server is down")


def skus_sent():
    """Return each SKU of the messages once, for the comparison."""
    return ", ".join({sku for text in MESSAGES for sku in text.splitlines()})


def test_a_delivery_takes_the_mouse_off_the_list():
    STOCK.receive("MOU-001", 5)
    assert STOCK.to_restock() == ["KEY-001"]


def test_a_failed_alert_is_not_in_the_history():
    notify(STOCK, broken_send, HISTORY, date.today())
    assert not HISTORY.was_sent("KEY-001", date.today())


def test_the_message_has_the_low_products():
    notify(STOCK, send, HISTORY, date.today())
    assert skus_sent() == "KEY-001"


def test_the_second_alert_of_the_day_sends_nothing():
    assert notify(STOCK, send, HISTORY, date.today()) == []
