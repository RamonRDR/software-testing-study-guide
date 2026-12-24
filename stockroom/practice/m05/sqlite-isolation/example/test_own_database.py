# practice/m05/sqlite-isolation/example/test_own_database.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import Product


@pytest.fixture
def path(tmp_path):
    return tmp_path / "stock.db"


@pytest.fixture
def connection(path):
    with closing(sqlite3.connect(path)) as connection:
        yield connection


@pytest.fixture
def stock(connection):
    stock = SqliteStock(connection)
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    return stock


def test_a_change_that_was_not_saved_is_invisible_to_others(stock, connection, path):
    connection.execute("UPDATE products SET quantity = 15 WHERE sku = 'CAB-001'")
    assert stock.get("CAB-001").quantity == 15
    with closing(sqlite3.connect(path)) as other:
        assert SqliteStock(other).get("CAB-001").quantity == 10


def test_the_next_test_has_the_original_data(stock):
    assert stock.get("CAB-001").quantity == 10
