# Isolated SQLite Persistence

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Test the SQLite storage with an isolated database, constraints and rollback

## Level

Mid-level. Allow 2 to 3 hours.

## Prerequisites

[An Isolated SQLite Database](../../modules/m05/sqlite-isolation/README.md) and [Transactions and Constraints](../../modules/m05/transactions-and-constraints/README.md). The suite also uses [Sharing Fixtures with conftest.py](../../modules/m03/conftest/README.md) and [Isolation and Test Order](../../modules/m03/isolation-and-order/README.md). The environment is active and the terminal is in the `stockroom` folder.

## Scenario

Until now, a small warehouse kept its stock in a JSON file. From next month, two programs will use the same SQLite file: the command line of the office and a tablet near the shelves. The class `SqliteStock`, in `stockroom/database.py`, is ready, and it promises the same operations and errors as `Stock`.

The office has three fears, all based on something that already happened:

- Somebody received 200 units, the program said that all was well, and the next morning the units were not there.
- An order with several products failed in the middle, and the first products had already left the stock.
- Another program wrote directly in the file and left a product with a negative quantity.

You will write the suite that answers these fears before the change. There is already a file with four tests. They pass, and none of them answers any of the three.

## Requirements

1. Each test has its own database, in a file inside `tmp_path`, created by the schema of `SqliteStock`. No connection is left open, even when a test fails.
2. The tests pass in any order, and each one also passes alone.
3. For adding, receiving, removing and an order with several products, a test proves that the result was saved, by reading it through another connection.
4. The change of one product leaves the other products as they were.
5. An order that fails after changing a product leaves every quantity as it was, both for the connection that tried and for the others.
6. A repeated SKU and an unknown product are refused with the same errors as in `Stock`, and the product already saved does not change.
7. Each constraint of the table `products` has a test in which the bad value reaches the table: `PRIMARY KEY`, the `NOT NULL` of the name and both `CHECK`.
8. The suite passes on the original code, in both orders, and catches the seven planted defects.
9. You change only the files in `practice/m09/isolated-sqlite-persistence/start`.

## Getting started

The file that you received:

```python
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
```

1. Run the checker, as shown in the next section. Before it looks for any defect, it refuses the suite. Read why.
2. For each of the four tests, write down what it needs from the ones before it. Then write down which of the three fears its name seems to answer, and why it does not.
3. Read `SCHEMA` and the methods of `SqliteStock`. Mark each `with self._connection:`. Each one is a promise to save everything or nothing.
4. Create the fixtures for the path, the connection and the stock. When the four tests pass in both orders, run the checker again: now it shows the defects.
5. Take one fear at a time. For the first, decide how a test can see what the tablet would see.

Two files of tests are easier to read than one: what is saved, and what is refused. A `conftest.py` in the same folder shares the fixtures.

## Check your work

```bash
python practice/check.py m09/isolated-sqlite-persistence
```

The checker runs the suite from the first test to the last, then from the last to the first, and only then plants the defects. A defect that stays `MISSED` here usually means one of two things: the test reads through the connection that made the change, or the operation fails before it changes anything.

The checker cannot see whether:

- the constraint of the reorder point and the one of the name are tested. No planted defect removes them;
- a connection stays open. On Windows this appears sooner, because an open file cannot be deleted;
- the refused order is checked from both sides, as requirement 5 asks.

Compare with the [solution](solution/README.md) at the end.

## Rubric

| Criterion | Needs work | Good | Excellent |
|---|---|---|---|
| Isolation | Tests share a connection or need an order | A file and a connection for each test, closed by the fixture | Each fixture has one task, and the tests ask only for what they use |
| Proof that data is saved | The result is read through the same connection | Another connection reads the file | One test closes the first connection before opening the second, as in real use |
| Rollback | The operation fails in its first step | A product changes before the error, and its quantity is checked | The test looks at the connection that failed and at another one, and can say what each sees |
| Constraints | The bad value stops in `Product` | The value reaches the table through SQL, and the message is checked | Each case breaks only one constraint |
| Level of the tests | The suite repeats all the cases of `tests/test_rules.py` with a database | Only what the database can break is tested here | The author can say, for each test, which risk needs a real file |

## Extensions

1. An order can also fail because a SKU does not exist, or because an amount is invalid. Is the rollback the same? Test it without writing the same test three times.
2. `SqliteHistory` records the alerts in the same file. None of the tests of the project checks that an alert is still there after the connection closes. Write that test. How do you know that it can fail?
3. What does the office see if it receives units exactly while the tablet is saving? Write a test that does not wait and does not depend on luck.

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
