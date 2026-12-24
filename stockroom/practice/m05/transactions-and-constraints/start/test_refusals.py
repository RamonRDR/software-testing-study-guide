# practice/m05/transactions-and-constraints/start/test_refusals.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product


@pytest.fixture
def connection():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield connection


@pytest.fixture
def stock(connection):
    stock = SqliteStock(connection)
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    return stock


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove("MOU-001", 4)
    assert [product.quantity for product in stock.products()] == [10, 3]


def test_negative_quantity_is_refused(stock):
    with pytest.raises(ValueError):
        stock.add(Product("KEY-001", "Keyboard", quantity=-1, reorder_point=2))
