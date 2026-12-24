# Choosing the Test Level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose between a unit and an integration test by the risk each one covers

## Prerequisites

[When There Are Too Many Mocks](../../../modules/m04/too-many-mocks/README.md), with the environment active and the terminal in the `stockroom` folder. The environment of M00 already has everything for this module. It includes FastAPI, which only the lesson about APIs uses.

## Concepts

A unit test checks one rule alone, in memory. An integration test checks that two or more parts work together: the code and a file, the code and a database, a command and the rules behind it.

Neither is better. Each one covers a different risk. Before writing the test, finish this sentence: "I am afraid that...".

- "...the rule gives the wrong answer for 4 units." The risk is in one rule. Write a unit test: it is fast, and its failure points to one place.
- "...the units received are not in the database tomorrow." The risk is in the connection between the code and the database. Only an integration test can see it, because the rule may be right and the result still be lost.

Test the many cases of a rule at the unit level. At the integration level, write a few tests for what only exists when the parts meet.

## Examples

One test of each level:

```python
# practice/m05/choosing-the-level/example/test_levels.py
import sqlite3
from contextlib import closing

from stockroom.database import SqliteStock
from stockroom.rules import Product, needs_restock


def test_product_at_its_reorder_point_needs_restock():
    assert needs_restock(Product("CAB-001", "USB cable", quantity=4, reorder_point=4))


def test_received_units_are_still_there_after_reopening(tmp_path):
    path = tmp_path / "stock.db"
    with closing(sqlite3.connect(path)) as connection:
        stock = SqliteStock(connection)
        stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
        stock.receive("CAB-001", 5)

    with closing(sqlite3.connect(path)) as connection:
        assert SqliteStock(connection).get("CAB-001").quantity == 15
```

`SqliteStock` has the same methods as `Stock`, but keeps the products in an SQLite database, which is a single file. `closing` closes the connection at the end of the block. The lesson about SQLite explains both in detail. Here, notice only that the test opens the file a second time, as the program would do the next day.

The other two commands plant a defect: `SqliteStock.receive` no longer saves the units. The first runs the tests of the rules, and the second runs the tests of the command line, where each command opens the database again:

```bash
python -m pytest -q practice/m05/choosing-the-level/example
python practice/check.py tests/test_rules.py --show database-does-not-save-receive
python practice/check.py tests/test_cli.py --show database-does-not-save-receive
```

## Expected results

```text
$ python -m pytest -q practice/m05/choosing-the-level/example
..                                                                       [100%]
2 passed in 0.03s
```

The tests of the rules do not see the defect. They are right: the rule still works.

```text
$ python practice/check.py tests/test_rules.py --show database-does-not-save-receive
............................                                             [100%]
28 passed in 0.03s
```

The tests of the command line do see it. The units received were lost, so the command that removes 15 units is refused:

```text
$ python practice/check.py tests/test_cli.py --show database-does-not-save-receive
..F......                                                                [100%]
=================================== FAILURES ===================================
___________________________ test_receive_and_remove ____________________________
suite/test_cli.py:44: in test_receive_and_remove
    assert run("remove", "CAB-001", "15") == (0, "CAB-001 now has 0 units\n", "")
E   AssertionError: assert (1, '', 'erro... remove 15\n') == (0, 'CAB-001 ... units\n', '')
E     
E     At index 0 diff: 1 != 0
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED suite/test_cli.py::test_receive_and_remove - AssertionError: assert (1...
1 failed, 8 passed in 0.09s
```

Notice the cost as well. The first suite says that a rule is not to blame. The second says that something is wrong, but the message talks about the exit code of `remove`, and the cause is in `receive`.

## Common errors

Repeating every case of a rule through the database: the suite becomes slow and finds nothing new. Replacing the database with a double in a test about saving: the double removes exactly the risk that you wanted to cover. Choosing the level by the folder or by habit: choose it by the sentence about the risk.

## Safety

An integration test touches something real. Use only files and databases that the test itself created, never a copy of real data.

## Guided activity

Part 1. For each planted defect, write down your prediction before running anything: which suite finds it, `tests/test_rules.py`, `tests/test_database.py` or both?

1. `restock-ignores-reorder-point`: a product at its reorder point does not need restock.
2. `remove-rejects-last-unit`: `remove` refuses to empty the stock.
3. `database-products-unordered`: the database returns the products in the order they were added.

Then check. These are the commands for the first defect; change the name for the others:

```bash
python practice/check.py tests/test_rules.py --show restock-ignores-reorder-point
python practice/check.py tests/test_database.py --show restock-ignores-reorder-point
```

For the defect that both suites find, which report takes you to the cause faster?

Part 2. Choose the level for each risk and say why:

1. A price with a discount is rounded the wrong way.
2. A product name with an accent comes back different from the file.
3. The program reads a column of the CSV file as if it were another.

Compare with the [answer](../answers/README.md#choosing-the-test-level).

## Summary

Name the risk first. If it is inside one rule, write a unit test. If it only exists when two parts meet, write an integration test, and keep those few.

## Navigation

[Guide](../../../README.md) · [Next: Files and CSV Import](../files-and-csv/README.md)
