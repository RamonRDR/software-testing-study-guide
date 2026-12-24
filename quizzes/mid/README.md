# Mid-level Quiz

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Level:** Mid-level

**How to use.** Answer the 12 questions before you open the answers. The comparison is exact: the letter, true or false, or the same text. A result does not certify a level. It shows which lessons to read again.

## Question 1

`quiz-mid-01` · Difficulty: hard

`notify` begins with this line: `skus = [sku for sku in stock.to_restock() if not history.was_sent(sku, today)]`. When the list is empty, it returns `[]` and sends nothing. The mouse needs restock. What does this code print?

```python
from datetime import date
from unittest.mock import Mock

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock

stock = Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])
history = Mock()
send = Mock()
result = notify(stock, send, history, date(2027, 1, 15))
print(len(result), send.call_count)
```

Write the exact text, with the same capital letters and spaces.

## Question 2

`quiz-mid-02` · Difficulty: easy

The fixture `connection` opens a database in memory. Which kind of double is `send` in this test?

```python
from datetime import date

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock


def test_the_subject_counts_the_products(connection):
    subjects = []

    def send(subject, text):
        subjects.append(subject)

    stock = Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])
    notify(stock, send, SqliteHistory(connection), date(2027, 1, 15))
    assert subjects == ["Products to restock: 1"]
```

- a) A spy, because it notes the calls and the test reads the notes
- b) A stub, because it gives the function a fixed answer
- c) A fake, because it delivers the message in a simpler way
- d) A mock, because the test asks it whether a call happened

## Question 3

`quiz-mid-03` · Difficulty: medium

This is a part of `cli.py`. A test of the `import` command wants to replace `read_products`, so that no file is read. Which target does `patch` need?

```python
# stockroom/cli.py
from stockroom.importer import read_products


def _import(stock, options):
    result = read_products(options.file)
    ...
```

- a) `"stockroom.importer.read_products"`
- b) `"stockroom.cli.importer.read_products"`
- c) `"stockroom.cli._import.read_products"`
- d) `"stockroom.cli.read_products"`

## Question 4

`quiz-mid-04` · Difficulty: easy

`new_reference` returns a text such as `ORD-20270115-0427`, with the date from `clock` and a number from `rng`. This test passes on any day and on every run.

```python
import random
from datetime import date

from stockroom.references import new_reference


def fixed_day():
    return date(2027, 1, 15)


def test_the_same_seed_gives_the_same_reference():
    first = new_reference(clock=fixed_day, rng=random.Random(7))
    second = new_reference(clock=fixed_day, rng=random.Random(7))
    assert first == second
```

True or false?

## Question 5

`quiz-mid-05` · Difficulty: hard

Units received yesterday are not in the database today. The code has lost the block that the comment mentions. Which test finds this defect?

```python
class SqliteStock:
    ...

    def receive(self, sku, amount):
        """Add units to one product."""
        # The correct code has "with self._connection:" around this line.
        self._save(rules.receive(self.get(sku), amount))
```

- a) Receive units, then read them with the same connection to the file
- b) Receive units, then read them with a second connection to the file
- c) Check `rules.receive` in memory with the smallest and larger amounts
- d) Replace the connection with a mock and check that `execute` was called

## Question 6

`quiz-mid-06` · Difficulty: medium

`remove_all` works inside a transaction, a group of changes that is saved completely or not at all. What does this code print?

```python
import sqlite3
from contextlib import closing

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product

with closing(sqlite3.connect(":memory:")) as connection:
    stock = SqliteStock(connection)
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    try:
        stock.remove_all({"CAB-001": 4, "MOU-001": 5})
    except InsufficientStock:
        print(stock.get("CAB-001").quantity)
```

Write the exact text, with the same capital letters and spaces.

## Question 7

`quiz-mid-07` · Difficulty: medium

The cable has 10 units. A test calls `main` to remove 99 of them, and then reads `capsys.readouterr()`. What should it expect?

```python
def main(arguments=None):
    """Run one command. Return 0, or 1 when the stock refuses it."""
    options = _parser().parse_args(arguments)
    with closing(sqlite3.connect(options.db)) as connection:
        try:
            return options.run(SqliteStock(connection), options)
        except (InsufficientStock, UnknownProduct, ValueError, OSError) as error:
            print(f"error: {error}", file=sys.stderr)
            return 1
```

- a) The return value 1, the message in `err`, and nothing in `out`
- b) The return value 1, the message in `out`, and nothing in `err`
- c) The exception `InsufficientStock`, caught with `pytest.raises`
- d) The exit code 2 of `argparse`, and the correct usage in `err`

## Question 8

`quiz-mid-08` · Difficulty: medium

`read_products` keeps the good rows, reports the others, and refuses a SKU that appeared before in the file. What is in `result`?

```python
def test_a_file_with_good_and_bad_rows(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(
        "sku,name,quantity,reorder_point\n"
        "CAB-001,USB cable,10,4\n"
        "MOU-001,Mouse,three,5\n"
        "CAB-001,Long cable,2,1\n"
        "KEY-001,Keyboard,0,2\n", encoding="utf-8")
    result = read_products(path)
```

- a) One product and three problems
- b) Three products and one problem
- c) Two products and two problems
- d) Nothing, because the call raises `ValueError`

## Question 9

`quiz-mid-09` · Difficulty: hard

This stock is empty. The API answers 404 for an unknown SKU, 409 when there is not enough stock, and 422 for data that is not valid. The smallest valid amount is 1. What does this code print?

```python
from fastapi.testclient import TestClient

from stockroom.api import create_app
from stockroom.stock import Stock

client = TestClient(create_app(Stock()))
response = client.post("/products/CAB-001/removals", json={"amount": 0})
print(response.status_code)
```

Write the exact text, with the same capital letters and spaces.

## Question 10

`quiz-mid-10` · Difficulty: hard

The file contains `[{"sku": "CAB-001"}]`, and `load` fails. The traceback shows two exceptions. Where is the origin of the problem?

```python
def load(path):
    """Return the stock saved in path."""
    try:
        items = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(items, list):
            raise ValueError("the file must contain a list of products")
        return Stock(Product(**item) for item in items)
    except (ValueError, TypeError) as error:
        raise ValueError(f"{path.name} is not a valid stock file") from error
```

- a) In the first exception: a `ValueError`, because the text is not JSON
- b) In the last exception: a `ValueError`, because the name of the file is wrong
- c) In the last exception: a second defect, in the code that handles the first
- d) In the first exception: a `TypeError`, because fields are missing

## Question 11

`quiz-mid-11` · Difficulty: medium

You will run `git bisect run` with a new test as the check. Why must the file of the test be in no commit?

- a) Because Git changes the files at each step, and an older commit would not have the test
- b) Because Git reads the exit code of pytest only for files that it does not follow
- c) Because the commit with the test would be the last one, and Git would call it bad
- d) Because pytest does not find new tests in the files of an older commit

## Question 12

`quiz-mid-12` · Difficulty: hard

An old version of `remove_all` took the units of one product at a time, in the order of the dictionary, and stopped at the first refusal. This regression test fails on that version.

```python
def test_a_refused_order_changes_nothing():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
    with pytest.raises(InsufficientStock):
        stock.remove_all({"MOU-001": 5, "CAB-001": 4})
    assert stock.get("CAB-001").quantity == 10
```

True or false?

## Navigation

[Guide](../../README.md) · [Answers](answers/README.md)
