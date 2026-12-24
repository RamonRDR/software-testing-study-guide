# practice/m07/suite-health/start/test_stock.py
import time

import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    time.sleep(0.05)  # Give the stock time to get ready.
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.mark.parametrize(("amount", "left"), [(2, 8), (3, 7), (4, 6)])
def test_remove_takes_units(stock, amount, left):
    stock.remove("CAB-001", amount)
    assert stock.get("CAB-001").quantity == left


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 1, "MOU-001": 4})


def test_to_restock(stock):
    assert "MOU-001" in stock.to_restock()
