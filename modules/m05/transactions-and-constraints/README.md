# Transactions and Constraints

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Verify that a failed operation rolls back and that constraints reject bad data

## Prerequisites

[An Isolated SQLite Database](../sqlite-isolation/README.md), with the environment active and the terminal in the `stockroom` folder. You also need basic SQL: `SELECT`, `INSERT` and `UPDATE`.

## Concepts

A database offers two protections that a list in memory does not have.

A transaction is a group of changes that is saved completely or not at all. In `sqlite3`, `with connection:` saves the changes when the block ends well, which is called commit. When an error leaves the block, it undoes them, which is called rollback.

A constraint is a rule written in the table itself. The database applies it to any program, including one that does not use our Python code:

```python
# from stockroom/database.py
CREATE TABLE IF NOT EXISTS products (
    sku TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity >= 0),
    reorder_point INTEGER NOT NULL CHECK (reorder_point >= 0)
);
```

`PRIMARY KEY` refuses a repeated SKU, `NOT NULL` refuses a missing name, and `CHECK` refuses a negative number. The error is `sqlite3.IntegrityError`.

Each protection needs a test that really reaches it. To test a rollback, something must have changed before the error. To test a constraint, the bad value must reach the table, without being stopped earlier by the Python code.

## Examples

These tests write SQL directly in the connection. One connection is enough here, so the database can stay in memory:

```python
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
```

```bash
python -m pytest -q practice/m05/transactions-and-constraints/example
```

## Expected results

```text
$ python -m pytest -q practice/m05/transactions-and-constraints/example
..                                                                       [100%]
2 passed in 0.02s
```

In the first test, the quantity had already changed to 7 when the second command failed. Because both were in the same transaction, the quantity is 10 again.

## Common errors

Testing the rollback with an operation that fails in its first step: there was nothing to undo, and the test passes even without a transaction. Testing a constraint through `Product`: the Python code refuses the value first, with `ValueError`, and the table is never asked. Expecting only `sqlite3.IntegrityError`: it is the same type for every constraint, so check the message as well. Putting the final `assert` inside the `pytest.raises` block: after the error, it does not run.

## Safety

Never remove a constraint from a real table to make a test or an import pass. The rows that it refuses show a problem that already exists.

## Guided activity

`SqliteStock.remove_all` takes units from several products, all of them or none. Here, unlike in `Stock`, each product is changed in the table before the next one is checked:

```python
# from stockroom/database.py
    def remove_all(self, amounts):
        """Take units from several products, all of them or none.

        amounts maps each SKU to the units to take. An error inside the
        with block undoes every change made in it.
        """
        with self._connection:
            for sku, amount in amounts.items():
                self._save(rules.remove(self.get(sku), amount))
```

The start folder has the same fixtures as the example and these tests:

```python
# from practice/m05/transactions-and-constraints/start/test_refusals.py
def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove("MOU-001", 4)
    assert [product.quantity for product in stock.products()] == [10, 3]


def test_negative_quantity_is_refused(stock):
    with pytest.raises(ValueError):
        stock.add(Product("KEY-001", "Keyboard", quantity=-1, reorder_point=2))
```

Their names promise the two protections, but the checker shows that neither is tested:

```bash
python practice/check.py m05/transactions-and-constraints
```

For each test, find out why it never reaches the protection, and correct it. Compare with the [answer](../answers/README.md#transactions-and-constraints).

## Summary

A transaction saves everything or nothing, and a constraint protects the table from any program. Test the first with an error after a change, and the second with a bad value sent directly to the table.

## Navigation

[Guide](../../../README.md) · [Previous: An Isolated SQLite Database](../sqlite-isolation/README.md) · [Next: Testing a Command Line](../command-line-tests/README.md)
