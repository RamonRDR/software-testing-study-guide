# practice/m09/isolated-sqlite-persistence/start/test_sqlite_stock.py
import sqlite3

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product

connection = sqlite3.connect(":memory:")
stock = SqliteStock(connection)


def test_add_and_read():
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    assert stock.get("CAB-001").quantity == 10


def test_receive():
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_refused_order():
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 99})
    assert stock.get("CAB-001").quantity == 15


def test_negative_quantity():
    with pytest.raises(ValueError):
        stock.add(Product("KEY-001", "Keyboard", quantity=-1, reorder_point=2))
