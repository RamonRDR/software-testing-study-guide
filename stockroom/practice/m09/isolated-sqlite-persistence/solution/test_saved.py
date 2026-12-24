# practice/m09/isolated-sqlite-persistence/solution/test_saved.py
import sqlite3
from contextlib import closing

from stockroom.database import SqliteStock
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_an_added_product_is_complete_in_the_next_connection(path):
    with closing(sqlite3.connect(path)) as connection:
        SqliteStock(connection).add(CABLE)
    with closing(sqlite3.connect(path)) as connection:
        assert SqliteStock(connection).products() == [CABLE]


def test_received_units_are_saved_for_that_product_only(stock, saved_quantities):
    stock.receive("CAB-001", 5)
    assert saved_quantities() == {"CAB-001": 15, "MOU-001": 3}


def test_removed_units_are_saved_for_that_product_only(stock, saved_quantities):
    stock.remove("CAB-001", 4)
    assert saved_quantities() == {"CAB-001": 6, "MOU-001": 3}


def test_an_order_with_two_products_is_saved(stock, saved_quantities):
    stock.remove_all({"CAB-001": 4, "MOU-001": 3})
    assert saved_quantities() == {"CAB-001": 6, "MOU-001": 0}
