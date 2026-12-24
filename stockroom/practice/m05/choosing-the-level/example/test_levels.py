# practice/m05/choosing-the-level/example/test_levels.py
import sqlite3
from contextlib import closing

from stockroom.database import SqliteStock
from stockroom.rules import Product, needs_restock


def test_product_at_its_reorder_point_needs_restock():
    assert needs_restock(Product("CAB-001", "USB cable", quantity=4, reorder_point=4))


def test_received_units_are_still_there_after_reopening(tmp_path):
    path = tmp_path / "stock.db"
    with closing(sqlite3.connect(path)) as connection:
        stock = SqliteStock(connection)
        stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
        stock.receive("CAB-001", 5)

    with closing(sqlite3.connect(path)) as connection:
        assert SqliteStock(connection).get("CAB-001").quantity == 15
