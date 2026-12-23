# practice/m03/isolation-and-order/start/test_orders.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

ORDER = {"CAB-001": 2, "MOU-001": 1}


@pytest.fixture(scope="module")
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove_all_takes_the_units(stock):
    stock.remove_all(ORDER)
    assert stock.get("CAB-001").quantity == 8


def test_refused_order_changes_nothing(stock):
    ORDER["MOU-001"] = 4
    with pytest.raises(InsufficientStock):
        stock.remove_all(ORDER)
    assert stock.get("CAB-001").quantity == 8
