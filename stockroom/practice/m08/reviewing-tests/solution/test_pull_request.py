# practice/m08/reviewing-tests/solution/test_pull_request.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("KEY-001", "Keyboard", quantity=2, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_received_units_are_added():
    stock = make_stock()
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_a_refused_removal_changes_no_product():
    stock = make_stock()
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10


def test_products_at_or_below_the_reorder_point_need_restock():
    assert make_stock().to_restock() == ["KEY-001", "MOU-001"]


def test_days_left_keeps_the_fraction():
    assert days_left(make_stock().get("CAB-001"), daily_use=4) == 2.5
