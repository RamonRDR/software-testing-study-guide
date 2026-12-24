# practice/m05/transactions-and-constraints/example/test_protections.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import Product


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


def test_an_error_undoes_the_whole_transaction(stock, connection):
    with pytest.raises(sqlite3.IntegrityError, match="UNIQUE constraint failed"):
        with connection:
            connection.execute("UPDATE products SET quantity = 7 WHERE sku = 'CAB-001'")
            connection.execute("INSERT INTO products VALUES ('MOU-001', 'Other', 1, 1)")
    assert stock.get("CAB-001").quantity == 10


def test_the_table_refuses_a_product_without_a_name(stock, connection):
    with pytest.raises(sqlite3.IntegrityError, match="NOT NULL constraint failed"):
        connection.execute("INSERT INTO products VALUES ('KEY-001', NULL, 1, 2)")
