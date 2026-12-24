# practice/m09/isolated-sqlite-persistence/solution/conftest.py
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
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    return stock


@pytest.fixture
def saved_quantities(path):
    """Read the file as another program would: with a connection of its own."""
    def read():
        with closing(sqlite3.connect(path)) as other:
            return dict(other.execute("SELECT sku, quantity FROM products"))

    return read
