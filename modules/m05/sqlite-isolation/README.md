# An Isolated SQLite Database

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Give each test its own SQLite database with a known schema and data

## Prerequisites

[Files and CSV Import](../files-and-csv/README.md), with the environment active and the terminal in the `stockroom` folder. You also need basic SQL: `SELECT`, `INSERT` and `UPDATE`.

## Concepts

SQLite keeps a whole database in one file, and Python can use it without installing anything, through the module `sqlite3`. A connection is an open conversation with that database.

Give each test its own database, with two things known in advance:

- The schema, which is the definition of the tables. `SqliteStock(connection)` creates the tables that are missing. Let it do so in the tests too. A copy of the schema in the test would become different from the real one.
- The data. The fixture adds a few products, and nothing else is there.

With `tmp_path`, the database is a new file for each test. There is also the special name `":memory:"`, which creates a database in memory that disappears when the connection closes. It is practical, but each connection to `":memory:"` receives a different database.

That difference matters. A connection sees its own changes even before they are saved. To know whether something was really saved, open a second connection to the same file.

## Examples

The fixture `path` gives the file, `connection` opens and closes it, and `stock` puts the data in. The first test changes a quantity without saving, and then looks at it from two sides:

```python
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
```

```bash
python -m pytest -q practice/m05/sqlite-isolation/example
```

## Expected results

```text
$ python -m pytest -q practice/m05/sqlite-isolation/example
..                                                                       [100%]
2 passed in 0.03s
```

The connection that made the change reads 15. The other one, on the same file, still reads 10. A test that only asked the first connection would say that everything was saved.

The second test starts from 10 again, in a new file.

## Common errors

Thinking that `with sqlite3.connect(path) as connection` closes the connection: it saves or undoes the changes, but leaves the connection open. Use `closing`. On Windows, an open file cannot be deleted. Using `":memory:"` to test whether data was saved: a second connection would see an empty database. "ScopeMismatch" with `tmp_path`: it has `function` scope, so a fixture that uses it cannot have a wider one.

## Safety

The path of the database must always come from the fixture. Never read it in a test from the configuration of the program: one day it could point to the real database.

## Guided activity

These two tests pass, but they share one database in memory:

```python
# practice/m05/sqlite-isolation/start/test_database.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import Product


@pytest.fixture(scope="module")
def connection():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield connection


@pytest.fixture(scope="module")
def stock(connection):
    stock = SqliteStock(connection)
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    return stock


def test_products_are_in_sku_order(stock):
    assert [product.quantity for product in stock.products()] == [10, 3]


def test_receive_adds_units(stock):
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15
```

Run the checker, which here also runs the tests in reverse order:

```bash
python practice/check.py m05/sqlite-isolation
```

First, give each test its own database, and run the checker again. A defect is still missed: the units received are not saved. Why does the test not see it, although it reads the quantity after `receive`? Change what is needed to find it. Compare with the [answer](../answers/README.md#an-isolated-sqlite-database).

## Summary

Each test creates its database, with the real schema and a few known products, and closes it at the end. To prove that something was saved, read it with another connection.

## Navigation

[Guide](../../../README.md) · [Previous: Files and CSV Import](../files-and-csv/README.md) · [Next: Transactions and Constraints](../transactions-and-constraints/README.md)
