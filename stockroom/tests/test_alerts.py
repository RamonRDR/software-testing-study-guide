import logging
from datetime import date

import pytest

from stockroom import alerts
from stockroom.rules import Product
from stockroom.stock import Stock

FRIDAY = date(2027, 1, 15)
SATURDAY = date(2027, 1, 16)


class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.sent

    def record(self, sku, day):
        self.sent.add((sku, day))


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.fixture
def history():
    return FakeHistory()


@pytest.fixture
def messages():
    return []


@pytest.fixture
def send(messages):
    return lambda subject, text: messages.append((subject, text))


def test_one_message_lists_the_low_products(stock, send, history, messages):
    assert alerts.notify(stock, send, history, FRIDAY) == ["KEY-001", "MOU-001"]
    assert messages == [("Products to restock: 2", "KEY-001\nMOU-001")]


def test_each_product_is_sent_once_a_day(stock, send, history, messages):
    alerts.notify(stock, send, history, FRIDAY)
    stock.remove("CAB-001", 6)
    assert alerts.notify(stock, send, history, FRIDAY) == ["CAB-001"]
    assert alerts.notify(stock, send, history, FRIDAY) == []
    assert len(messages) == 2
    assert len(alerts.notify(stock, send, history, SATURDAY)) == 3


def test_a_failed_message_is_logged_and_tried_again(stock, send, history, caplog):
    def broken(subject, text):
        raise ConnectionRefusedError("server is down")

    assert alerts.notify(stock, broken, history, FRIDAY) == []
    assert caplog.record_tuples == [
        ("stockroom.alerts", logging.ERROR,
         "alert not sent for KEY-001, MOU-001: server is down")]
    assert alerts.notify(stock, send, history, FRIDAY) == ["KEY-001", "MOU-001"]


def test_a_sent_message_is_logged(stock, send, history, caplog):
    caplog.set_level(logging.INFO)
    alerts.notify(stock, send, history, FRIDAY)
    assert caplog.messages == ["alert sent for KEY-001, MOU-001"]


@pytest.mark.parametrize(("buyer", "expected"), [
    (None, "buyer@example.com"), ("ana@example.com", "ana@example.com")])
def test_daily_alert_mails_the_buyer(stock, history, monkeypatch, buyer, expected):
    mails = []
    monkeypatch.setattr(alerts, "send_mail", lambda *mail: mails.append(mail))
    if buyer:
        monkeypatch.setenv("STOCKROOM_BUYER", buyer)
    else:
        monkeypatch.delenv("STOCKROOM_BUYER", raising=False)
    before = date.today()
    alerts.daily_alert(stock, history)
    assert mails == [(expected, "Products to restock: 2", "KEY-001\nMOU-001")]
    assert {day for _, day in history.sent} <= {before, date.today()}
