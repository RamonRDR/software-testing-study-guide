# practice/m05/sqlite-isolation/start/test_database.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import Product


@pytest.fixture(scope="module")
def connection():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield connection


@pytest.fixture(scope="module")
def stock(connection):
    stock = SqliteStock(connection)
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    return stock


def test_products_are_in_sku_order(stock):
    assert [product.quantity for product in stock.products()] == [10, 3]


def test_receive_adds_units(stock):
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15
