# practice/m11/random-operations/start/test_two_stocks.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import Product
from stockroom.stock import Stock

SKUS = ["CAB-001", "HUB-001", "KEY-001", "MOU-001"]


def make_products():
    return [Product(sku, f"Product {sku}", quantity=5, reorder_point=2) for sku in SKUS]


@pytest.fixture
def stocks():
    """Return the same products in memory and in a database."""
    with closing(sqlite3.connect(":memory:")) as connection:
        memory, database = Stock(), SqliteStock(connection)
        for product in make_products():
            memory.add(product)
            database.add(product)
        yield memory, database


def test_one_delivery_and_one_removal(stocks):
    for stock in stocks:
        stock.receive("CAB-001", 3)
        stock.remove("MOU-001", 2)
    memory, database = stocks
    assert database.products() == memory.products()
