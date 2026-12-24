# practice/m09/isolated-sqlite-persistence/solution/test_refused.py
import sqlite3

import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import UnknownProduct


def test_a_repeated_sku_is_refused_and_the_first_product_stays(stock):
    first = stock.get("CAB-001")
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))
    assert stock.get("CAB-001") == first


def test_an_unknown_product_is_refused(stock):
    with pytest.raises(UnknownProduct, match="KEY-001 is not in the stock"):
        stock.receive("KEY-001", 1)


def test_an_order_that_fails_on_its_second_product_is_undone(stock, saved_quantities):
    with pytest.raises(InsufficientStock, match="MOU-001 has 3 units"):
        stock.remove_all({"CAB-001": 4, "MOU-001": 4})
    assert [product.quantity for product in stock.products()] == [10, 3]
    assert saved_quantities() == {"CAB-001": 10, "MOU-001": 3}


@pytest.mark.parametrize(("command", "message"), [
    pytest.param("UPDATE products SET quantity = -1",
                 "CHECK constraint failed", id="negative quantity"),
    pytest.param("UPDATE products SET reorder_point = -1",
                 "CHECK constraint failed", id="negative reorder point"),
    pytest.param("INSERT INTO products VALUES ('KEY-001', NULL, 1, 2)",
                 "NOT NULL constraint failed: products.name", id="missing name"),
    pytest.param("INSERT INTO products VALUES ('CAB-001', 'Copy', 1, 2)",
                 "UNIQUE constraint failed: products.sku", id="repeated sku"),
])
def test_the_table_refuses_bad_data_from_any_program(stock, connection, command, message):
    with pytest.raises(sqlite3.IntegrityError, match=message):
        connection.execute(command)
