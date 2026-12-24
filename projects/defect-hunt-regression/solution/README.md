# Defect Hunt & Regression: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

Three reports describe defects. Report 4 does not: `needs_restock` says "at or below its reorder point", so a mouse with 5 units and reorder point 5 is marked on purpose.

These are the regression tests:

```python
# practice/m09/defect-hunt-regression/solution/test_reports.py
"""Regression tests for the reports of the week."""
import sqlite3
from contextlib import closing

import pytest

from stockroom.cli import main
from stockroom.database import SqliteStock
from stockroom.rules import Product

DELIVERY = """\
sku,name,quantity,reorder_point
CAB-001,USB cable,10,4
KEY-001,Keyboard,1,2
"""


@pytest.fixture
def run(tmp_path, capsys):
    """Run a command on one database. Return the code, the output and the errors."""
    def run(*arguments):
        code = main(["--db", str(tmp_path / "stock.db"), *arguments])
        return code, *capsys.readouterr()
    return run


@pytest.fixture
def import_text(run, tmp_path):
    """Write the text to a CSV file and import it."""
    def import_text(text):
        path = tmp_path / "delivery.csv"
        path.write_text(text, encoding="utf-8")
        return run("import", str(path))
    return import_text


def test_a_good_file_is_imported(import_text):
    assert import_text(DELIVERY) == (0, "2 products added\n", "")


def test_a_corrected_row_is_imported_after_the_wrong_one(import_text, run):
    header = "sku,name,quantity,reorder_point\n"
    code, output, errors = import_text(header + "KEY-001,Keyboard,x,2\nKEY-001,Keyboard,1,2\n")
    assert (code, output) == (1, "1 products added\n")
    assert errors == "line 2: quantity must be a whole number\n"
    assert run("list")[1] == "KEY-001      1  Keyboard  restock\n"


def test_a_removal_changes_only_its_sku_when_names_are_equal():
    black = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    white = Product("CAB-002", "USB cable", quantity=8, reorder_point=4)
    with closing(sqlite3.connect(":memory:")) as connection:
        stock = SqliteStock(connection)
        stock.add(black)
        stock.add(white)
        stock.remove("CAB-002", 1)
        assert stock.get("CAB-001") == black
        assert stock.get("CAB-002").quantity == 7


def test_a_known_sku_alone_gives_exit_code_1(import_text):
    import_text(DELIVERY)
    code, output, errors = import_text("sku,name,quantity,reorder_point\nCAB-001,USB cable,10,4\n")
    assert (code, output) == (1, "0 products added\n")
    assert errors == "CAB-001 is already in the stock\n"
```

**Report 1.** The reduced case has two rows, the wrong one and the good one, with the same SKU. Changing the name or removing the cable makes no difference. Removing the wrong row makes the good one enter. The code marked the SKU as seen before it knew whether the row was good. The module says that good rows are kept, so only a good row may mark its SKU. In `code/importer.py`:

```python
# from practice/m09/defect-hunt-regression/solution/code/importer.py
        for row in rows:
            try:
                product = _product(row)
                if product.sku in seen:
                    raise ValueError(f"{product.sku} appears more than once")
            except ValueError as error:
                problems.append(f"line {rows.line_num}: {error}")
            else:
                seen.add(product.sku)
                products.append(product)
```

**Report 2.** The reduced case has two products with the same name. The longer name and the mouse are irrelevant, and so is the busy day. The change was saved by name, but only the SKU identifies a product. In `code/database.py`:

```python
# from practice/m09/defect-hunt-regression/solution/code/database.py
    def _save(self, product):
        self._connection.execute("UPDATE products SET quantity = ? WHERE sku = ?",
                                 (product.quantity, product.sku))
```

**Report 3.** The reduced case has one product, imported twice. The exit code looked only at the problems of the file, and forgot the ones that appear when each product is added. The docstring says that any problem gives exit code 1. The last line of `code/cli.py`:

```python
# from practice/m09/defect-hunt-regression/solution/code/cli.py
    return 1 if problems else 0
```

The other lines of the three modules do not change.

**Answer to Report 4**, for example: "The list is following the rule of the project: a product needs restock when it is at or below its reorder point. With 5 units you still have time to order before the shelf is empty. If you want the warning only at 4 units, set the reorder point of the mouse to 4. If the rule should change for all the products, we can talk about it with the team."

## Expected result

```text
$ python practice/check.py m09/defect-hunt-regression --solution
Acceptance tests that pass on your code: 5
Tests that pass on the correct code: 4
caught  m09-import-refuses-corrected-row: a good row is refused after a bad row with the same SKU
caught  m09-database-changes-same-name: a change reaches every product with the same name
caught  m09-import-hides-known-sku: a product that is already in the stock does not change the exit code
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

This is the test of Report 2 when its defect comes back:

```text
$ python practice/check.py m09/defect-hunt-regression --solution --show m09-database-changes-same-name
..F.                                                                     [100%]
=================================== FAILURES ===================================
___________ test_a_removal_changes_only_its_sku_when_names_are_equal ___________
suite/test_reports.py:58: in test_a_removal_changes_only_its_sku_when_names_are_equal
    assert stock.get("CAB-001") == black
E   AssertionError: assert Product(sku='...order_point=4) == Product(sku='...order_point=4)
E     
E     Omitting 3 identical items, use -vv to show
E     Differing attributes:
E     ['quantity']
E     
E     Drill down into differing attribute quantity:
E       quantity: 7 != 10
=========================== short test summary info ============================
FAILED suite/test_reports.py::test_a_removal_changes_only_its_sku_when_names_are_equal
1 failed, 3 passed in 0.04s
```

The message shows the black cable with 7 units instead of 10, as in the report: a product that nobody touched.

## Decisions

**The tests use the level where the report happened, except one.** Reports 1 and 3 are about a command, its output and its exit code, so their tests call `main`. For Report 2, a test with `SqliteStock` is shorter and the message shows the two products side by side. The same test through the command line would also be right.

**The case of Report 1 keeps `x` in place of the empty cell.** Any invalid quantity shows the defect. An empty cell, as in the report, is just as good. What matters is that the row is refused for its own reason.

**The tests compare the whole error output.** With only the exit code, the test of Report 1 would pass even with the defect, because the file has a wrong line in both cases.

**Rejected: removing the check of repeated SKUs.** It would make Report 1 disappear, and two good rows with the same SKU would enter in silence. The acceptance test has a third row for this reason.

**Rejected: a condition for products with equal names.** It would treat the example and keep the cause, which is to identify a product by something that may repeat.

## Extensions

1. For Report 1, a suite with a repeated good row and with a wrong row of another SKU, but never with the two things on the same SKU. For Report 2, a suite in which every product has a different name, which looks natural and hides the defect. For Report 3, a suite with both kinds of problem in the same import, so one kind hides the other. In the three cases each condition is tested, and the combination or the separate case is not.
2. In this code, `receive` and `remove` save through the same function, so one test already fails if the defect returns. A second one would add little now. If somebody separates the two operations later, it would add protection. Both decisions are good when the reason is written. The acceptance tests check both, because they cannot know how you wrote your code.
3. First, the decision in writing, with who asked for it. Then the test of the boundary, updated to the new rule and seen failing. Then `needs_restock` and its docstring. Then the other places that repeat the rule in words, such as the documentation, and `label`, which compares the numbers by itself and would stay with the old rule.

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
