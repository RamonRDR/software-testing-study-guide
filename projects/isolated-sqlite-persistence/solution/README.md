# Isolated SQLite Persistence: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

The fixtures, shared by the two files:

```python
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
```

What must be saved:

```python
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
```

What must be refused:

```python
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
```

## Expected result

```text
$ python practice/check.py m09/isolated-sqlite-persistence --solution
Tests that pass on the correct code: 11
caught  m09-database-forgets-add: an added product is lost when the connection closes
caught  database-does-not-save-receive: units received are lost when the connection closes
caught  m09-database-open-erases: opening the stock again erases the products
caught  m09-database-changes-every-row: a change to one product changes all of them
caught  m09-database-add-overwrites: adding a repeated SKU replaces the saved product
caught  database-saves-before-failing: a failed remove_all keeps the changes made before the error
caught  database-allows-negative: the table accepts a negative quantity
Planted defects caught: 7 of 7
This does not prove that the suite is complete.
```

The suite has already passed in both orders when the first line appears.

## Decisions

**Why the original suite answered nothing.** The connection was created once, when the file was imported, so each test needed the ones before it. Besides that, `:memory:` has no file that another connection could open. The first fear could not be tested there, whatever the tests did.

**The tablet is a second connection.** `saved_quantities` opens the file with its own connection and asks with plain SQL. If it used the connection of the test, it would also see changes that were not saved. It does not use `SqliteStock`, because the question is what is in the file, for any program.

**Adding has a test without the fixture `stock`.** This is the most hidden defect. If `add` does not save, the product stays pending in the connection. The next `receive` opens `with self._connection:` and, at the end, saves everything pending, the product included. So a test that adds, receives and then looks at the file finds nothing wrong. This one adds, closes and opens again, without any other operation. See which tests fail with the defect:

```bash
python practice/check.py m09/isolated-sqlite-persistence --solution --show m09-database-forgets-add
```

Two tests fail: this one and the refused order. In the second, the products of the fixture are still pending, so the rollback of the order takes them away too.

**The refused order is checked from both sides.** Two different mistakes lead to a half order:

- If the change of each product is saved at once, both connections see 6 cables instead of 10.
- If there is no transaction at all, the change stays pending. The connection that failed sees 6, and the others still see 10. The next successful operation would save it, without anyone asking.

The checker plants only the first. The second is found by the line that uses `stock.products()`.

**The order of the products in the refused order matters.** The cable comes first and is valid. If the mouse came first, the operation would fail before any change, and there would be nothing to undo.

**The constraints receive SQL.** `Product` refuses -1 long before the table, so only SQL shows the last protection. The message says which kind of constraint acted, because `sqlite3.IntegrityError` is the same type for all.

**Alternatives refused:**

- A database for the whole module, cleaned between the tests. It would be a little faster, but the cleaning is one more thing that can fail. These tests take a fraction of a second.
- Deleting the file by hand at the end. `closing` closes the connection, also when a test fails, and pytest removes old temporary folders by itself.
- Testing every invalid amount through the database. The rules have their own suite. Here, one refusal in the middle of an order is enough to test the transaction.

## Extensions

**1. Other errors in the middle of an order.** The rollback does not depend on the type of the error: `with self._connection:` undoes the changes when any exception leaves the block. The three cases have the same shape, so they fit in one test. `CABLE` and `MOUSE` are the two products of the fixture:

```python
# from practice/m09/isolated-sqlite-persistence/extension/test_other_failures.py
@pytest.mark.parametrize(("second", "amount", "error"), [
    pytest.param("KEY-001", 1, UnknownProduct, id="unknown product"),
    pytest.param("MOU-001", 0, ValueError, id="zero units"),
    pytest.param("MOU-001", "2", TypeError, id="amount as text"),
])
def test_any_error_undoes_the_order(stock, second, amount, error):
    with pytest.raises(error):
        stock.remove_all({"CAB-001": 4, second: amount})
    assert stock.products() == [CABLE, MOUSE]
```

**2. The alert after closing.**

```python
# from practice/m09/isolated-sqlite-persistence/extension/test_other_failures.py
def test_an_alert_is_remembered_by_the_next_connection(connection, path):
    SqliteHistory(connection).record("MOU-001", FRIDAY)
    with closing(sqlite3.connect(path)) as other:
        assert SqliteHistory(other).was_sent("MOU-001", FRIDAY)
```

To know that it can fail, plant the defect by hand in a copy of the project: in `record`, change `with self._connection:` to `if True:`. The insertion is still done, but nobody saves it, and the second connection does not find the alert. In real use, the buyer would receive the same alert again after each restart.

**3. Two programs at once.** SQLite allows one writer at a time. Normally, the second one waits up to five seconds, and then fails with `database is locked`. The fixture of this extension asks for a wait of zero:

```python
# from practice/m09/isolated-sqlite-persistence/extension/test_other_failures.py
@pytest.fixture
def connection(path):
    with closing(sqlite3.connect(path, timeout=0)) as connection:
        yield connection
```

The test takes the place of the tablet and starts to write with `BEGIN IMMEDIATE`, a command that reserves the right to write at once. Everything happens in one thread, in a fixed order, so there is no luck involved:

```python
# from practice/m09/isolated-sqlite-persistence/extension/test_other_failures.py
def test_a_change_is_refused_while_another_program_is_saving(stock, path):
    with closing(sqlite3.connect(path)) as other:
        other.execute("BEGIN IMMEDIATE")
        with pytest.raises(sqlite3.OperationalError, match="database is locked"):
            stock.receive("CAB-001", 5)
        other.rollback()
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15
```

The office sees an error, and not a wrong quantity. After the tablet finishes, the same operation works. `stockroom/cli.py` does not treat `OperationalError`, so today the office would see a traceback. This is a good subject for an issue, and not for a silent change in this suite.

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
