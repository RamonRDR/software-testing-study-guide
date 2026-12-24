import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.database import SqliteHistory, SqliteStock
from stockroom.rules import InsufficientStock, Product
from stockroom.stock import UnknownProduct

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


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
    stock.add(MOUSE)
    stock.add(CABLE)
    return stock


def test_products_are_in_sku_order(stock):
    assert stock.products() == [CABLE, MOUSE]
    assert stock.to_restock() == ["MOU-001"]


def test_add_rejects_a_repeated_sku(stock):
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))
    assert stock.get("CAB-001") == CABLE


def test_changes_are_saved_for_the_next_connection(stock, path):
    stock.receive("CAB-001", 5)
    stock.remove("MOU-001", 3)
    with closing(sqlite3.connect(path)) as other:
        assert [p.quantity for p in SqliteStock(other).products()] == [15, 0]


@pytest.mark.parametrize("operation", ["receive", "remove"])
def test_unknown_product(stock, operation):
    with pytest.raises(UnknownProduct, match="KEY-001 is not in the stock"):
        getattr(stock, operation)("KEY-001", 1)


def test_remove_all_takes_every_amount(stock):
    stock.remove_all({"CAB-001": 2, "MOU-001": 1})
    assert [p.quantity for p in stock.products()] == [8, 2]


def test_failed_remove_all_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.products() == [CABLE, MOUSE]


def test_the_database_refuses_a_negative_quantity(stock, connection):
    with pytest.raises(sqlite3.IntegrityError, match="CHECK constraint failed"):
        connection.execute("UPDATE products SET quantity = -1")


def test_history_remembers_each_product_and_day(connection):
    history = SqliteHistory(connection)
    history.record("CAB-001", date(2027, 1, 15))
    history.record("CAB-001", date(2027, 1, 15))
    assert history.was_sent("CAB-001", date(2027, 1, 15))
    assert not history.was_sent("CAB-001", date(2027, 1, 16))
    assert not history.was_sent("MOU-001", date(2027, 1, 15))
