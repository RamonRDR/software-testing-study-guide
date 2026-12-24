# practice/m09/isolated-sqlite-persistence/extension/test_other_failures.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.database import SqliteHistory, SqliteStock
from stockroom.rules import Product
from stockroom.stock import UnknownProduct

FRIDAY = date(2027, 1, 15)
CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


@pytest.fixture
def path(tmp_path):
    return tmp_path / "stock.db"


@pytest.fixture
def connection(path):
    with closing(sqlite3.connect(path, timeout=0)) as connection:
        yield connection


@pytest.fixture
def stock(connection):
    stock = SqliteStock(connection)
    stock.add(CABLE)
    stock.add(MOUSE)
    return stock


@pytest.mark.parametrize(("second", "amount", "error"), [
    pytest.param("KEY-001", 1, UnknownProduct, id="unknown product"),
    pytest.param("MOU-001", 0, ValueError, id="zero units"),
    pytest.param("MOU-001", "2", TypeError, id="amount as text"),
])
def test_any_error_undoes_the_order(stock, second, amount, error):
    with pytest.raises(error):
        stock.remove_all({"CAB-001": 4, second: amount})
    assert stock.products() == [CABLE, MOUSE]


def test_an_alert_is_remembered_by_the_next_connection(connection, path):
    SqliteHistory(connection).record("MOU-001", FRIDAY)
    with closing(sqlite3.connect(path)) as other:
        assert SqliteHistory(other).was_sent("MOU-001", FRIDAY)


def test_a_change_is_refused_while_another_program_is_saving(stock, path):
    with closing(sqlite3.connect(path)) as other:
        other.execute("BEGIN IMMEDIATE")
        with pytest.raises(sqlite3.OperationalError, match="database is locked"):
            stock.receive("CAB-001", 5)
        other.rollback()
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15
