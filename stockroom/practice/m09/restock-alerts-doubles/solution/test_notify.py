# practice/m09/restock-alerts-doubles/solution/test_notify.py
from datetime import date

import pytest

from stockroom.alerts import notify

THURSDAY = date(2027, 1, 14)
FRIDAY = date(2027, 1, 15)


@pytest.fixture
def messages():
    return []


@pytest.fixture
def send(messages):
    return lambda subject, text: messages.append((subject, text))


def test_the_buyer_receives_one_message_with_the_low_products(
        stock, send, history, messages):
    assert notify(stock, send, history, FRIDAY) == ["KEY-001", "MOU-001"]
    assert messages == [("Products to restock: 2", "KEY-001\nMOU-001")]


def test_nothing_is_sent_when_no_product_is_low(stock, send, history, messages):
    stock.receive("KEY-001", 10)
    stock.receive("MOU-001", 10)
    assert notify(stock, send, history, FRIDAY) == []
    assert messages == []


def test_a_second_call_on_the_same_day_sends_nothing(stock, send, history, messages):
    notify(stock, send, history, FRIDAY)
    assert notify(stock, send, history, FRIDAY) == []
    assert len(messages) == 1


def test_a_product_that_becomes_low_later_is_sent_alone(
        stock, send, history, messages):
    notify(stock, send, history, FRIDAY)
    stock.remove("CAB-001", 6)
    assert notify(stock, send, history, FRIDAY) == ["CAB-001"]
    assert messages[1:] == [("Products to restock: 1", "CAB-001")]


def test_the_products_are_sent_again_on_the_next_day(stock, send, history):
    notify(stock, send, history, THURSDAY)
    assert notify(stock, send, history, FRIDAY) == ["KEY-001", "MOU-001"]


@pytest.mark.parametrize("error", [ConnectionRefusedError, TimeoutError])
def test_a_message_that_failed_is_tried_again(stock, send, history, messages, error):
    def broken_send(subject, text):
        raise error("no answer")

    assert notify(stock, broken_send, history, FRIDAY) == []
    assert notify(stock, send, history, FRIDAY) == ["KEY-001", "MOU-001"]
    assert len(messages) == 1
