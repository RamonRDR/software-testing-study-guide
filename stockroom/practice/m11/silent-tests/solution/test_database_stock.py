# practice/m11/silent-tests/solution/test_database_stock.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product


@pytest.fixture
def stock():
    with closing(sqlite3.connect(":memory:")) as connection:
        stock = SqliteStock(connection)
        stock.add(Product("MOU-001", "Mouse", quantity=9, reorder_point=5))
        stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
        yield stock


def test_only_low_products_need_restock(stock):
    stock.remove("MOU-001", 4)
    assert stock.to_restock() == ["MOU-001"]


def test_a_removal_above_the_stock_is_refused(stock):
    with pytest.raises(InsufficientStock, match="CAB-001 has 10 units, cannot remove 11"):
        stock.remove("CAB-001", 11)


def test_products_come_in_sku_order(stock):
    skus = [product.sku for product in stock.products()]
    assert skus == ["CAB-001", "MOU-001"]
