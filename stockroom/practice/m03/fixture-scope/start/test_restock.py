# practice/m03/fixture-scope/start/test_restock.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture(scope="module")
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=4, reorder_point=4)])


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 2)
    assert stock.get("CAB-001").quantity == 2


def test_product_at_its_reorder_point_needs_restock(stock):
    assert stock.to_restock() == ["CAB-001"]
