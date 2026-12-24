# practice/m11/silent-tests/start/test_database_stock.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import Product


@pytest.fixture
def stock():
    with closing(sqlite3.connect(":memory:")) as connection:
        stock = SqliteStock(connection)
        stock.add(Product("MOU-001", "Mouse", quantity=9, reorder_point=5))
        stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
        yield stock


def test_only_low_products_need_restock(stock):
    for sku in stock.to_restock():
        product = stock.get(sku)
        assert product.quantity <= product.reorder_point


def test_a_removal_above_the_stock_is_refused(stock):
    with pytest.raises(Exception):
        stock.remove("CAB-001")


def test_products_come_in_sku_order(stock):
    skus = [product.sku for product in stock.products()]
    skus.sort()
    assert skus == ["CAB-001", "MOU-001"]
