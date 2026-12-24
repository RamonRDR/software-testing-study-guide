# practice/m10/mock-objects-and-checks/test_mocks.py
from datetime import date
from unittest.mock import MagicMock, Mock, call, create_autospec

import pytest

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.references import new_reference
from stockroom.rules import Product
from stockroom.stock import Stock

FRIDAY = date(2027, 1, 15)
SATURDAY = date(2027, 1, 16)


def make_stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


def make_history(was_sent=False):
    history = Mock()
    history.was_sent.return_value = was_sent
    return history


def test_an_unconfigured_mock_counts_as_true():
    history = Mock()
    assert bool(history.was_sent("MOU-001", FRIDAY)) is True
    assert notify(make_stock(), Mock(), history, FRIDAY) == []


def test_only_magicmock_works_with_with():
    with MagicMock() as server:
        server.send_message("text")
    with pytest.raises(TypeError):
        with Mock():
            pass


def test_the_history_refuses_a_call_without_the_day():
    history = create_autospec(SqliteHistory, instance=True)
    with pytest.raises(TypeError, match="missing a required argument: 'day'"):
        history.was_sent("MOU-001")


def test_a_chosen_number():
    rng = Mock()
    rng.randrange.return_value = 427
    assert new_reference(lambda: FRIDAY, rng) == "ORD-20270115-0427"


def test_a_failed_alert_works_the_next_time():
    send = Mock(side_effect=[ConnectionRefusedError("server is down"), None])
    history = make_history()
    assert notify(make_stock(), send, history, FRIDAY) == []
    assert notify(make_stock(), send, history, FRIDAY) == ["MOU-001"]


def test_the_message_lists_the_low_products():
    send = Mock()
    notify(make_stock(), send, make_history(), FRIDAY)
    send.assert_called_once_with("Products to restock: 1", "MOU-001")


def test_two_low_products_need_one_message():
    stock = make_stock()
    stock.add(Product("KEY-001", "Keyboard", quantity=1, reorder_point=2))
    send = Mock()
    notify(stock, send, make_history(), FRIDAY)
    send.assert_called_once()


def test_nothing_is_sent_twice_on_one_day():
    send = Mock()
    notify(make_stock(), send, make_history(was_sent=True), FRIDAY)
    send.assert_not_called()


def test_the_text_has_one_line_for_each_product():
    send = Mock()
    notify(make_stock(), send, make_history(), FRIDAY)
    subject, text = send.call_args.args
    assert text.splitlines() == ["MOU-001"]


def test_each_day_is_recorded():
    history = make_history()
    for day in (FRIDAY, SATURDAY):
        notify(make_stock(), Mock(), history, day)
    assert history.record.call_args_list == [
        call("MOU-001", FRIDAY), call("MOU-001", SATURDAY)]
