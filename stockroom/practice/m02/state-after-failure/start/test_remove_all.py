# practice/m02/state-after-failure/start/test_remove_all.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove_all_refuses_more_than_the_stock():
    stock = make_stock()
    with pytest.raises(InsufficientStock, match="MOU-001 has 3 units, cannot remove 4"):
        stock.remove_all({"MOU-001": 4, "CAB-001": 1})
