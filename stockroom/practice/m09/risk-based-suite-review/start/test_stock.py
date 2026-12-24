# practice/m09/risk-based-suite-review/start/test_stock.py
from unittest import mock

import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove(stock):
    stock.remove("CAB-001", 3)
    assert stock._products["CAB-001"].quantity == 7


def test_remove_calls_the_rule(stock):
    with mock.patch("stockroom.rules.remove") as remove:
        stock.remove("CAB-001", 3)
    remove.assert_called_once()


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10
