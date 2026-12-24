# Challenges: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Junior

### 1. The list to restock

The test has one product for each situation: above the reorder point, exactly at it, below it and with no units. An empty product is below its reorder point like any other, but code often treats 0 in a special way, so it deserves its own place.

The comparison with the whole list does the rest. It fails if the order changes, if a product is missing and if the list has names in place of SKUs. A comparison of the length, as in the start test, or of a set would let some of these pass. The products are added out of order on purpose: with products that are already in order, the test could not see that nothing sorts them.

The second test says what happens when there is nothing to order. Both use `Stock`, so they prove nothing about `SqliteStock`, which has its own code for this list.

```python
# practice/m11/restock-list/solution/test_restock_list.py
from stockroom.rules import Product
from stockroom.stock import Stock


def make_product(sku, quantity):
    """Return a product with reorder point 5. Its name does not matter here."""
    return Product(sku, f"Product {sku}", quantity=quantity, reorder_point=5)


def test_low_and_empty_products_come_in_sku_order():
    stock = Stock([
        make_product("PEN-001", quantity=0),
        make_product("CAB-001", quantity=6),
        make_product("MOU-001", quantity=5),
        make_product("HUB-001", quantity=1),
    ])
    assert stock.to_restock() == ["HUB-001", "MOU-001", "PEN-001"]


def test_nothing_low_gives_an_empty_list():
    stock = Stock([make_product("CAB-001", quantity=6)])
    assert stock.to_restock() == []
```

**Lesson:** [Data Factories](../../modules/m03/data-factories/README.md), [Comparing Numbers and Collections](../../modules/m01/comparing-values/README.md), [Equivalence Partitions](../../modules/m02/equivalence-partitions/README.md)

### 2. The text of a label

Two kinds of label and three states of the stock give six rows, and each row is one case of the parametrization.

The empty product on the shelf shows why the order of the conditions matters: 0 units is also below the reorder point, so two rules seem to apply, and the text says which one wins. The product exactly at its reorder point has 4 units because that is where a star can disappear by one unit. The three rows of the box look repetitive, but they are the ones that notice a box label that loses its units when the stock is low or empty.

The table is complete for these two conditions and for this name. It says nothing about long names, which the function cuts, or about spaces around the name.

```python
# practice/m11/label-table/solution/test_label_table.py
import pytest

from stockroom.labels import label
from stockroom.rules import Product


def make_label(quantity, box):
    """Return the label of a cable with reorder point 4."""
    cable = Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)
    return label(cable, f=1 if box else 0)


@pytest.mark.parametrize(("quantity", "box", "text"), [
    pytest.param(0, False, "001 OUT USB CABLE", id="shelf, empty"),
    pytest.param(4, False, "001 * USB CABLE", id="shelf, at the reorder point"),
    pytest.param(5, False, "001 USB CABLE", id="shelf, enough"),
    pytest.param(0, True, "001 USB CABLE x0", id="box, empty"),
    pytest.param(4, True, "001 USB CABLE x4", id="box, at the reorder point"),
    pytest.param(5, True, "001 USB CABLE x5", id="box, enough"),
])
def test_label(quantity, box, text):
    assert make_label(quantity, box) == text
```

**Lesson:** [Decision Tables](../../modules/m02/decision-tables/README.md), [Parametrized Tests](../../modules/m02/parametrization/README.md)

### 3. Orders that make no sense

A target of 4, equal to the reorder point, is the first value that must be refused. A target of 1 is refused too, but it would also be refused by a wrong rule that accepts 4. The pair 4 and 5 fixes the limit from both sides.

A box of 0 units shows why the type and the message matter. Without its check, the division would also stop the program, but with `ZeroDivisionError`, which tells the person nothing about the box. `match` makes sure that the refusal comes from the right rule: here the target of 20 is valid, so only the box can be the reason.

The target as text could be converted to 20 by code that tries to help. The rule says that it is refused, and the test keeps that decision. The test for text covers only the target: the same mistake in the box would pass. Negative numbers have no test either, because they are in the same group as 0.

```python
# practice/m11/impossible-orders/solution/test_impossible_orders.py
import pytest

from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product


@pytest.fixture
def cable():
    return Product("CAB-001", "USB cable", quantity=2, reorder_point=4)


def test_target_equal_to_the_reorder_point_is_refused(cable):
    with pytest.raises(ValueError, match="target must be above the reorder point"):
        boxes_to_order(cable, target=4, box=10)


def test_target_one_above_the_reorder_point_is_accepted(cable):
    assert boxes_to_order(cable, target=5, box=10) == 1


def test_box_without_units_is_refused(cable):
    with pytest.raises(ValueError, match="box must be at least 1"):
        boxes_to_order(cable, target=20, box=0)


def test_box_with_one_unit_is_accepted(cable):
    assert boxes_to_order(cable, target=20, box=1) == 18


def test_target_as_text_is_refused(cable):
    with pytest.raises(TypeError, match="target must be a whole number"):
        boxes_to_order(cable, target="20", box=10)
```

**Lesson:** [Invalid Input and Negative Cases](../../modules/m02/negative-cases/README.md), [Boundary Values](../../modules/m02/boundary-values/README.md), [Testing Exceptions](../../modules/m01/testing-exceptions/README.md)

### 4. Files that cannot be loaded

The three broken files stop in three different steps, so they are three kinds of input and not three examples of one.

`{}` is valid JSON, but it is not a list. A `load` that forgets this check goes through an object with no elements and returns an empty stock, without any error. This is the worst result: the shop opens with no products and nobody knows why. The product with only a SKU fails with `TypeError` inside `load`. The rule promises `ValueError`, so a caller that waits for one would stop with the other. The name of the file is in `match`, and it is not the name of the examples in the documentation, so it can only come from the path.

The last test protects the other side: a rule that refuses too much would close the shop on its first day. The suite does not test a repeated SKU, a negative quantity or a file that does not exist.

```python
# practice/m11/broken-stock-files/solution/test_broken_files.py
import pytest

from stockroom.storage import load


@pytest.mark.parametrize("text", [
    pytest.param("not json", id="not json"),
    pytest.param("{}", id="not a list"),
    pytest.param('[{"sku": "CAB-001"}]', id="missing fields"),
])
def test_broken_file_is_refused_with_its_name(tmp_path, text):
    path = tmp_path / "monday.json"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ValueError, match="monday.json is not a valid stock file"):
        load(path)


def test_empty_list_is_a_valid_file(tmp_path):
    path = tmp_path / "monday.json"
    path.write_text("[]", encoding="utf-8")
    assert load(path).products() == []
```

**Lesson:** [Temporary Files with tmp_path](../../modules/m03/tmp-path/README.md), [Testing Exceptions](../../modules/m01/testing-exceptions/README.md), [Parametrized Tests](../../modules/m02/parametrization/README.md)

## Mid-level

### 5. What the API answers

A status of 200 says that the request was accepted, not that the answer is right. The comparison of the whole body notices a quantity from before the removal, and it would also notice a field that changes its name, which breaks the other program in the same way.

The unknown SKU has a documented status and a reason. If the application stops handling that case, the error leaves the application and the test client raises it inside the test, where a real server would answer 500. The third test needs both parts. The status shows that the text was refused, and the second request shows that nothing left the stock.

The suite says nothing about two programs that remove at the same moment, or about what happens in the network. The other routes and the refusal above the stock would need their own tests.

```python
# practice/m11/api-answers/solution/test_answers.py
import pytest
from fastapi.testclient import TestClient

from stockroom.api import create_app
from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def client():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    return TestClient(create_app(stock))


def test_removal_answers_with_the_new_quantity(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 3})
    assert response.status_code == 200
    assert response.json() == {
        "sku": "CAB-001", "name": "USB cable", "quantity": 7, "reorder_point": 4}


def test_unknown_product_is_not_found(client):
    response = client.get("/products/KEY-001")
    assert response.status_code == 404
    assert response.json() == {"detail": "KEY-001 is not in the stock"}


def test_amount_as_text_is_refused_and_changes_nothing(client):
    response = client.post("/products/CAB-001/removals", json={"amount": "3"})
    assert response.status_code == 422
    assert client.get("/products/CAB-001").json()["quantity"] == 10
```

**Lesson:** [Testing a Small API](../../modules/m05/api-tests/README.md), [State After a Failure](../../modules/m02/state-after-failure/README.md)

### 6. The second import

The removal between the two imports is the important step. Without it, the shop and the file both have 10 cables, and a second import that overwrites the product would leave the same number. With 7 in the shop and 10 in the file, the list shows which one stayed.

The order of the rows is also chosen. The mouse comes after the cable that exists, so an import that stops at the first refusal loses it. The total is 1 while the file has 2 products, so the two ways of counting give different numbers.

One test has several checks, and here this is right: they describe a single event as the person sees it. It runs through `main` because the rule joins the file, the database and the output. The suite does not cover a file with bad rows in the same import, or a database that another program is using.

```python
# practice/m11/second-import/solution/test_second_import.py
import pytest

from stockroom.cli import main

HEADER = "sku,name,quantity,reorder_point\n"


@pytest.fixture
def run(tmp_path, capsys):
    """Run a command on one database. Return the code, the output and the errors."""
    def run(*arguments):
        code = main(["--db", str(tmp_path / "stock.db"), *arguments])
        return code, *capsys.readouterr()
    return run


@pytest.fixture
def import_rows(run, tmp_path):
    """Import a CSV file with these rows."""
    def import_rows(*rows):
        path = tmp_path / "delivery.csv"
        path.write_text(HEADER + "\n".join(rows) + "\n", encoding="utf-8")
        return run("import", str(path))
    return import_rows


def test_second_import_adds_only_what_is_new(import_rows, run):
    import_rows("CAB-001,USB cable,10,4")
    run("remove", "CAB-001", "3")
    code, output, errors = import_rows("CAB-001,USB cable,10,4", "MOU-001,Mouse,9,5")
    assert (code, output) == (1, "1 products added\n")
    assert errors == "CAB-001 is already in the stock\n"
    assert run("list")[1] == "CAB-001      7  USB cable\nMOU-001      9  Mouse\n"
```

**Lesson:** [Testing a Command Line](../../modules/m05/command-line-tests/README.md), [Files and CSV Import](../../modules/m05/files-and-csv/README.md), [Choosing the Test Level](../../modules/m05/choosing-the-level/README.md)

### 7. Mail without a server

The double takes the place of `smtplib.SMTP`, as `mail.py` finds it. Everything before that point is real: the configuration, the message and the call. This is what makes the test worth something.

The fake keeps the server name, so a fixed name in the code is noticed: the test uses `mail.example.com`, which is not a usual default. The time limit is compared with `None` and not with 10. The rule is that a limit exists, and a change from 10 to 15 seconds should not turn the test red. The subject and the text are different on purpose: with the same text in both, a swap would be invisible.

A mock with `autospec` would also be a good answer. The fake is longer, and its failures are easier to read. Neither one proves that a real server accepts the message, asks for a password or is reachable. For that you need a test in an environment with a real server, run separately.

```python
# practice/m11/mail-without-server/solution/test_mail.py
import pytest

from stockroom import mail


class FakeServer:
    """Take the place of smtplib.SMTP and keep what it receives."""

    def __init__(self, host, timeout=None):
        self.host, self.timeout, self.messages = host, timeout, []

    def __enter__(self):
        return self

    def __exit__(self, *error):
        return False

    def send_message(self, message):
        self.messages.append(message)


@pytest.fixture
def servers(monkeypatch):
    """Return the list of the servers that the code opens."""
    opened = []

    def open_server(*arguments, **options):
        opened.append(FakeServer(*arguments, **options))
        return opened[-1]

    monkeypatch.setattr(mail.smtplib, "SMTP", open_server)
    monkeypatch.setenv("STOCKROOM_MAIL_HOST", "mail.example.com")
    return opened


def test_the_configured_server_is_used_with_a_time_limit(servers):
    mail.send_mail("buyer@example.com", "Restock", "MOU-001")
    assert [server.host for server in servers] == ["mail.example.com"]
    assert servers[0].timeout is not None


def test_the_message_has_its_subject_and_text(servers):
    mail.send_mail("buyer@example.com", "Restock", "MOU-001")
    (message,) = servers[0].messages
    assert message["To"] == "buyer@example.com"
    assert message["Subject"] == "Restock"
    assert message.get_content() == "MOU-001\n"
```

**Lesson:** [Where to Patch and autospec](../../modules/m04/where-to-patch/README.md), [Hand-Written Fakes](../../modules/m04/hand-written-fakes/README.md), [Replacing Values with monkeypatch](../../modules/m04/monkeypatch/README.md)

### 8. A fake that tells the truth

The parametrized fixture runs each rule on both histories, so a difference appears as one red case with the name of the side that is wrong.

The fake kept only the last day of each SKU, and `test_a_new_alert_does_not_erase_the_one_before` shows it. In the start file this was invisible, because its only test recorded one alert. A set of pairs of SKU and day is shorter and follows the whole contract.

On the side of the database, the day before and the day after are both checked: a comparison with the wrong sign accepts one of them. The second SKU begins with the same letters as the first, because two very different SKUs would not notice a history that keeps only part of the code. The repeated record looks harmless, and in a table with a key it can be an error.

The checker plants defects only in `SqliteHistory`, so it cannot tell whether you ran the contract on the fake. The contract also says only what these four rules say. It does not prove that the data is still there after the connection closes, because the database here is in memory.

```python
# practice/m11/trusted-fake/solution/test_history.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.database import SqliteHistory

THURSDAY = date(2027, 1, 14)
FRIDAY = date(2027, 1, 15)
SATURDAY = date(2027, 1, 16)


class FakeHistory:
    """The history of alerts for fast tests, without a database."""

    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.sent

    def record(self, sku, day):
        self.sent.add((sku, day))


@pytest.fixture(params=["fake", "sqlite"])
def history(request):
    if request.param == "fake":
        yield FakeHistory()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteHistory(connection)


def test_an_alert_counts_only_for_its_day(history):
    history.record("CAB-001", FRIDAY)
    sent = [history.was_sent("CAB-001", day) for day in (THURSDAY, FRIDAY, SATURDAY)]
    assert sent == [False, True, False]


def test_a_new_alert_does_not_erase_the_one_before(history):
    history.record("CAB-001", THURSDAY)
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", THURSDAY)


def test_an_alert_counts_only_for_its_sku(history):
    history.record("CAB-001", FRIDAY)
    assert not history.was_sent("CAB-002", FRIDAY)


def test_the_same_alert_can_be_recorded_twice(history):
    history.record("CAB-001", FRIDAY)
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", FRIDAY)
```

**Lesson:** [Contracts Between Layers](../../modules/m05/contract-between-layers/README.md), [Hand-Written Fakes](../../modules/m04/hand-written-fakes/README.md), [Parametrized Fixtures](../../modules/m03/parametrized-fixtures/README.md)

## Senior

### 9. Green here, red on a clean machine

The test looked for the file from the folder where the command was started, and not from the folder where the test is. `Path(__file__)` is the path of the test file, so `with_name("supplier.csv")` finds the file next to it, wherever the suite is copied. To write the content in `tmp_path` is also a good answer, and it lets the reader see the data. A file is better when it is the real one that the supplier sent.

To skip the test would hide a fact: the test never said where its data was. To run it again could not help, because the failure happens every time in a new folder.

The start test counted the products and the problems, so it could not see a damaged name or a message without the column. The comparisons with the whole product and the whole message can.

The suite is now independent of the folder. It does not prove that it is independent of everything else in a machine, such as the version of Python, the operating system or the variables of the environment.

```python
# practice/m11/clean-machine/solution/test_supplier_file.py
from pathlib import Path

from stockroom.importer import read_products
from stockroom.rules import Product

FILE = Path(__file__).with_name("supplier.csv")


def test_the_good_row_keeps_its_accents():
    cable = Product("CAB-001", "Cabo de ligação", quantity=10, reorder_point=4)
    assert read_products(FILE).products == [cable]


def test_the_problem_says_the_line_and_the_column():
    assert read_products(FILE).problems == ["line 3: quantity must be a whole number"]
```

**Lesson:** [The Suite in CI](../../modules/m08/suite-in-ci/README.md), [Temporary Files with tmp_path](../../modules/m03/tmp-path/README.md)

### 10. Tests that cannot fail

The first test has its `assert` inside a loop, and no product of the fixture is low. The list is empty, so the loop never runs. Even with a low product, it would accept a list that is always empty. The corrected test takes the mouse to exactly 5 units and says which SKUs it expects.

The second one accepts any exception. The call has no amount, so Python raises `TypeError` before Stockroom does anything. The test would pass with any rule. `pytest.raises` needs the documented exception, and `match` shows that the refusal has the right reason.

The third one sorts the list before it compares it. The test does the work of the code, and then checks its own work.

The three have the same cause: nobody saw them fail. A name and a green color are a promise, and only a failure for the right reason confirms it. The corrected suite has one example for each rule. It does not test what the stock looks like after the refused removal, for example.

```python
# practice/m11/silent-tests/solution/test_database_stock.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product


@pytest.fixture
def stock():
    with closing(sqlite3.connect(":memory:")) as connection:
        stock = SqliteStock(connection)
        stock.add(Product("MOU-001", "Mouse", quantity=9, reorder_point=5))
        stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
        yield stock


def test_only_low_products_need_restock(stock):
    stock.remove("MOU-001", 4)
    assert stock.to_restock() == ["MOU-001"]


def test_a_removal_above_the_stock_is_refused(stock):
    with pytest.raises(InsufficientStock, match="CAB-001 has 10 units, cannot remove 11"):
        stock.remove("CAB-001", 11)


def test_products_come_in_sku_order(stock):
    skus = [product.sku for product in stock.products()]
    assert skus == ["CAB-001", "MOU-001"]
```

**Lesson:** [Reviewing Tests](../../modules/m08/reviewing-tests/README.md), [Checking a Suite with Planted Defects](../../modules/m07/planted-defects/README.md), [Testing Exceptions](../../modules/m01/testing-exceptions/README.md)

### 11. Two commands, one function

`_change` receives the operation in `options.change`, and the parser decides which one it is. The two old functions disappear, and the difference between the commands stays in one place. Another good answer keeps the name of the operation and uses a condition.

When two functions become one, the usual mistakes are three. Both commands may end up with the same operation: the tests use different amounts and different results, 15 and 7, so a wrong operation changes the number. The message may show the amount and not the total: 5 and 15 are different on purpose. The message may also be written before the operation: when it works nobody sees it, but a refused removal then writes a quantity that does not exist. Only the comparison of the empty output with the refusal shows this.

The tests are the same before and after the change, and that is what makes them useful. They do not call `_receive`, `_remove` or `_change`. A test tied to those names would have to change together with the code and could not say whether the behavior stayed.

The fixed test that counts `now has` is a rule of this exercise, not an example to follow in your own suite. It reads the text of the code. And the tests do not cover `list`, `import` or an amount that is not a number.

```python
# practice/m11/command-refactor/solution/code/cli.py
"""The command line: python -m stockroom --db stock.db list"""
import argparse
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

from stockroom.database import SqliteStock
from stockroom.importer import read_products
from stockroom.rules import InsufficientStock, needs_restock
from stockroom.stock import UnknownProduct


def main(arguments=None):
    """Run one command. Return 0, or 1 when the stock refuses it."""
    options = _parser().parse_args(arguments)
    with closing(sqlite3.connect(options.db)) as connection:
        try:
            return options.run(SqliteStock(connection), options)
        except (InsufficientStock, UnknownProduct, ValueError, OSError) as error:
            print(f"error: {error}", file=sys.stderr)
            return 1


def _parser():
    parser = argparse.ArgumentParser(prog="stockroom", description="A small inventory.")
    parser.add_argument("--db", required=True, help="the SQLite file, created if missing")
    commands = parser.add_subparsers(required=True, metavar="command")
    command = commands.add_parser("list", help="show the products")
    command.set_defaults(run=_list)
    for name, change in (("receive", SqliteStock.receive), ("remove", SqliteStock.remove)):
        command = commands.add_parser(name, help=f"{name} units of one product")
        command.add_argument("sku")
        command.add_argument("amount", type=int)
        command.set_defaults(run=_change, change=change)
    command = commands.add_parser("import", help="add the products of a CSV file")
    command.add_argument("file", type=Path)
    command.set_defaults(run=_import)
    return parser


def _list(stock, options):
    for product in stock.products():
        mark = "  restock" if needs_restock(product) else ""
        print(f"{product.sku}  {product.quantity:>5}  {product.name}{mark}")
    return 0


def _change(stock, options):
    """Receive or remove units, and only then show the new quantity."""
    options.change(stock, options.sku, options.amount)
    print(f"{options.sku} now has {stock.get(options.sku).quantity} units")
    return 0


def _import(stock, options):
    """Add the good rows and report the others. Any problem gives exit code 1."""
    result = read_products(options.file)
    problems, added = list(result.problems), 0
    for product in result.products:
        try:
            stock.add(product)
            added += 1
        except ValueError as error:
            problems.append(str(error))
    print(f"{added} products added")
    for problem in problems:
        print(problem, file=sys.stderr)
    return 1 if problems else 0
```

```python
# practice/m11/command-refactor/solution/test_commands.py
import pytest

from stockroom.cli import main


@pytest.fixture
def run(tmp_path, capsys):
    """Run a command on a database with 10 cables. Return code, output and errors."""
    def run(*arguments):
        code = main(["--db", str(tmp_path / "stock.db"), *arguments])
        return code, *capsys.readouterr()

    path = tmp_path / "products.csv"
    path.write_text("sku,name,quantity,reorder_point\nCAB-001,USB cable,10,4\n",
                    encoding="utf-8")
    run("import", str(path))
    return run


def test_receive_adds_and_shows_the_total(run):
    assert run("receive", "CAB-001", "5") == (0, "CAB-001 now has 15 units\n", "")


def test_remove_takes_and_shows_the_total(run):
    assert run("remove", "CAB-001", "3") == (0, "CAB-001 now has 7 units\n", "")


@pytest.mark.parametrize(("arguments", "message"), [
    (["remove", "CAB-001", "11"], "CAB-001 has 10 units, cannot remove 11"),
    (["remove", "KEY-001", "1"], "KEY-001 is not in the stock"),
    (["receive", "KEY-001", "1"], "KEY-001 is not in the stock"),
])
def test_refused_command_writes_only_the_error(run, arguments, message):
    assert run(*arguments) == (1, "", f"error: {message}\n")
```

**Lesson:** [Refactoring with Tests](../../modules/m08/refactoring-with-tests/README.md), [Testing Legacy Code](../../modules/m08/legacy-code/README.md), [Testing a Command Line](../../modules/m05/command-line-tests/README.md)

### 12. Many operations, one answer

The memory stock works as a model: it is simple, so its answer is the expected one, and the test does not need to know any result in advance. The property is that the two always agree.

Each planted defect needs a situation that small examples rarely reach: a product that arrives at zero, a product with more than 40 units and an order with three products or more. Nobody had to think of them, because the variety reaches them. The comparison after each step matters as much. At the end of 60 operations you would only know that something went wrong, and here the message shows the first operation that made a difference.

`random.Random(seed)` makes the runs equal. Without it, this would be a flaky test: a real defect would appear one day and hide the next. The five seeds are five different days, always the same ones.

There are three limits. If the two stocks have the same mistake, they agree and the test is green. This is a real risk here, because both use `rules.py`, so the rules need their own examples. The amounts and the seeds that were chosen also decide what is reached: a problem above 1,000 units would stay hidden. And a failure here is a beginning: reduce it and write a small regression test with a name.

```python
# practice/m11/random-operations/solution/test_two_stocks.py
import random
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

SKUS = ["CAB-001", "HUB-001", "KEY-001", "MOU-001"]


def make_products():
    return [Product(sku, f"Product {sku}", quantity=5, reorder_point=2) for sku in SKUS]


@pytest.fixture
def stocks():
    """Return the same products in memory and in a database."""
    with closing(sqlite3.connect(":memory:")) as connection:
        memory, database = Stock(), SqliteStock(connection)
        for product in make_products():
            memory.add(product)
            database.add(product)
        yield memory, database


def random_operation(rng):
    """Choose the name of an operation and its arguments."""
    if rng.random() < 0.5:
        return "receive", (rng.choice(SKUS), rng.randint(1, 20))
    skus = rng.sample(SKUS, rng.randint(1, 4))
    return "remove_all", ({sku: rng.randint(1, 8) for sku in skus},)


def result(stock, operation, arguments):
    """Return what the operation did: nothing special, or the text of the refusal."""
    try:
        getattr(stock, operation)(*arguments)
    except InsufficientStock as error:
        return str(error)
    return "done"


@pytest.mark.parametrize("seed", range(5))
def test_the_database_does_the_same_as_the_memory(stocks, seed):
    memory, database = stocks
    rng = random.Random(seed)
    for step in range(60):
        operation, arguments = random_operation(rng)
        expected = result(memory, operation, arguments)
        where = f"seed {seed}, step {step}: {operation} {arguments}"
        assert result(database, operation, arguments) == expected, where
        assert database.products() == memory.products(), where
```

**Lesson:** [Invariants and Property Thinking](../../modules/m02/invariants-and-properties/README.md), [Flaky Tests](../../modules/m07/flaky-tests/README.md), [Contracts Between Layers](../../modules/m05/contract-between-layers/README.md)

## Navigation

[Guide](../../README.md) · [Back to the questions](../README.md)
