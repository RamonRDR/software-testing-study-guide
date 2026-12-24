# M05 Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Answers to the guided activities of M05. Try each activity first. When a question is open, the text says what a good answer needs.

## Choosing the Test Level

Part 1:

| Defect | `tests/test_rules.py` | `tests/test_database.py` |
|---|---|---|
| `restock-ignores-reorder-point` | finds it | misses it |
| `remove-rejects-last-unit` | finds it | finds it |
| `database-products-unordered` | misses it | finds it |

The first defect needs a product exactly at its reorder point. The tests of the database have none, and they do not need one: that case belongs to the rule. The third is not in any rule, so only a test with the database can see it.

Both suites find `remove-rejects-last-unit`, because one test of the database removes all three mice. The report of the rules is faster to use: the test is called `test_remove_can_empty_the_stock`, and the failure is in the first call. In the other, the test is about saving, and the error crosses three functions of `database.py` and `rules.py` before the cause.

Part 2:

1. Unit. It is a calculation, and it has many cases.
2. Integration. The risk is in writing the file and reading it again.
3. Integration. The risk is in how the program and the file agree on the columns.

A good answer names the risk in each case, and not only the level.

## Files and CSV Import

```python
# practice/m05/files-and-csv/solution/test_partial_file.py
from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


def test_bad_rows_are_reported_and_the_good_ones_stay(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(
        HEADER
        + "CAB-001,USB cable,10,4\n"
        + "MOU-001,Mouse,three,5\n"
        + "CAB-001,Another cable,1,0\n"
        + "KEY-001,Keyboard,1,2\n",
        encoding="utf-8")
    result = read_products(path)
    assert [product.sku for product in result.products] == ["CAB-001", "KEY-001"]
    assert result.problems == [
        "line 3: quantity must be a whole number",
        "line 4: CAB-001 appears more than once",
    ]
```

```text
$ python practice/check.py m05/files-and-csv --solution
Tests that pass on the correct code: 1
caught  import-stops-at-first-problem: the rows after the first problem are lost
caught  import-reports-wrong-line: the line number of a problem is one less
caught  import-keeps-repeated-sku: a repeated SKU in the file is not reported
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

A bad row at the end does not show whether the importer continued, so there is now a keyboard after the bad rows. The number of problems was right even with the wrong line, and only the text shows the difference. The repeated SKU needs its own row, because the first test had none.

A separate test for the repeated SKU is also a good answer. What matters is a good row after a bad one, the full text of the problems, and the SKUs of the products that came in.

## An Isolated SQLite Database

```python
# practice/m05/sqlite-isolation/solution/test_database.py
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


def test_products_are_in_sku_order(stock):
    assert [product.quantity for product in stock.products()] == [10, 3]


def test_received_units_are_saved(stock, path):
    stock.receive("CAB-001", 5)
    with closing(sqlite3.connect(path)) as other:
        assert SqliteStock(other).get("CAB-001").quantity == 15
```

```text
$ python practice/check.py m05/sqlite-isolation --solution
Tests that pass on the correct code: 2
caught  database-does-not-save-receive: units received are lost when the connection closes
caught  database-products-unordered: products come in the order they were added
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

In the start folder, the receive test changed the cables to 15 for the test of the order as well, when it ran first.

After giving each test its own database, the defect was still missed because `stock.get` used the same connection that made the change. A connection sees its own changes even when they were not saved. Reading with another connection, on a file, shows only what was saved. With `":memory:"`, the second connection would open another database, empty, so the file is necessary here.

## Transactions and Constraints

```python
# from practice/m05/transactions-and-constraints/solution/test_refusals.py
def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert [product.quantity for product in stock.products()] == [10, 3]


def test_the_table_refuses_a_negative_quantity(stock, connection):
    with pytest.raises(sqlite3.IntegrityError, match="CHECK constraint failed"):
        connection.execute("UPDATE products SET quantity = -1 WHERE sku = 'CAB-001'")
```

```text
$ python practice/check.py m05/transactions-and-constraints --solution
Tests that pass on the correct code: 2
caught  database-saves-before-failing: a failed remove_all keeps the changes made before the error
caught  database-allows-negative: the table accepts a negative quantity
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

The first test asked for only one product, and `rules.remove` refused it before any change. With nothing to undo, a version without a rollback gives the same result. Now the cables leave first, and the refusal of the mice has to bring them back. The order matters: with the mice first, the test would again miss the defect.

In the second test, the error came from `Product`, before the database. The new test sends the value directly to the table. A good answer explains, for each test, where the operation was stopped before.

## Testing a Command Line

```python
# practice/m05/command-line-tests/solution/test_refused_command.py
import subprocess
import sys

from stockroom.cli import main


def test_unknown_product_is_refused(tmp_path, capsys):
    code = main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"])
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == "error: KEY-001 is not in the stock\n"
    assert code == 1


def test_the_process_ends_with_the_code_of_the_command(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom",
         "--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"],
        capture_output=True, text=True, encoding="utf-8")
    assert result.returncode == 1
```

```text
$ python practice/check.py m05/command-line-tests --solution
Tests that pass on the correct code: 2
caught  cli-errors-in-output: refused operations write the error to the normal output
caught  cli-always-succeeds: a refused operation ends with exit code 0
caught  m05-process-loses-exit-code: the process ends with exit code 0 after a refusal
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

The old test joined the output and the errors, so it did not matter where the message appeared, and it ignored the value that `main` returned.

The third defect replaces `raise SystemExit(main())` with `main()`. The function still returns 1, but nobody passes the number on to the operating system, and the process ends with 0. No test that calls `main` directly can see this.

## Testing a Small API

```python
# from practice/m05/api-tests/solution/test_refusals.py
def test_removal_above_the_stock_is_refused(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 11})
    assert response.status_code == 409
    assert response.json() == {"detail": "CAB-001 has 10 units, cannot remove 11"}


def test_zero_units_is_an_invalid_request(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 0})
    assert response.status_code == 422
```

```text
$ python practice/check.py m05/api-tests --solution
Tests that pass on the correct code: 2
caught  api-refusal-is-404: an order above the stock answers 404 instead of 409
caught  m05-api-hides-reason: the refusal does not say how many units there are
caught  api-accepts-zero: the API passes zero units on to the stock
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

With `!= 200`, the statuses 404 and 409 looked the same. The message in the body is what tells the person how many units there are.

With `api-accepts-zero`, the test fails with `ValueError: amount must be at least 1`, and no response arrives. The API let the 0 through, the rule refused it, and the application does not handle that error. `TestClient` passes the exception on to the test. A real client would receive a 500, as if the server had broken, when the mistake was in the request.

## Contracts Between Layers

The tests do not change. This is the fixture:

```python
# from practice/m05/contract-between-layers/solution/test_stock_contract.py
@pytest.fixture(params=["memory", "sqlite"])
def stock(request):
    if request.param == "memory":
        yield Stock()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteStock(connection)
```

At the top, the file now also imports `sqlite3`, `closing` and `SqliteStock`.

```text
$ python practice/check.py m05/contract-between-layers --solution
Tests that pass on the correct code: 6
caught  add-replaces-product: adding a repeated SKU replaces the product
caught  database-products-unordered: products come in the order they were added
caught  database-saves-before-failing: a failed remove_all keeps the changes made before the error
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Three tests became six. `add-replaces-product` is in `Stock`, and the other two are in `SqliteStock`, so a suite with only one of the sides cannot find them all.

1. Yes. Whoever uses a stock may expect that error from either one.
2. No. A `Stock` in memory never promised this. It belongs to the tests of the database.
3. No. The table is a detail of `SqliteStock`. In both, the code already refuses a negative quantity in `Product`, and that rule has its own tests.

## Fast and Reliable Integration Tests

```python
# practice/m05/reliable-integration/solution/test_alerts.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock

FRIDAY = date(2027, 1, 15)
SATURDAY = date(2027, 1, 16)


@pytest.fixture
def history():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteHistory(connection)


@pytest.fixture
def stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


@pytest.fixture
def messages():
    return []


@pytest.fixture
def send(messages):
    return lambda subject, text: messages.append((subject, text))


def test_alert_is_not_repeated_on_the_same_day(stock, history, send, messages):
    assert notify(stock, send, history, FRIDAY) == ["MOU-001"]
    assert notify(stock, send, history, FRIDAY) == []
    assert messages == [("Products to restock: 1", "MOU-001")]


def test_alert_is_sent_again_on_the_next_day(stock, history, send):
    notify(stock, send, history, FRIDAY)
    assert notify(stock, send, history, SATURDAY) == ["MOU-001"]
```

```text
$ python practice/check.py m05/reliable-integration --solution
Tests that pass on the correct code: 2
caught  alert-repeats: the same product is sent again on the same day
caught  history-ignores-day: an alert counts for every day
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

- Network: `send` puts the message in a list.
- Clock: `FRIDAY` and `SATURDAY` are fixed.
- Shared state: without `scope="module"`, each test has its own history. That is why the first test now makes both calls. Before, the second test depended on what the first had recorded.

`daily_alert` asks the clock for the date, and the clock only gives today. To see the next day, the test would have to wait for it, or replace a name inside the module, as in M04. With `notify`, the day is only an argument.

A good answer keeps `SqliteHistory`. With a fake in its place, the suite would miss `history-ignores-day`, because that defect is in the SQL.

[Back to the guide](../../../README.md)
