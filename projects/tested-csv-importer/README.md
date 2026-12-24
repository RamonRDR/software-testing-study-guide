# Tested CSV Importer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Test and complete a CSV importer that reports each rejected line

## Level

Junior. Allow 2 to 4 hours.

## Prerequisites

[Temporary Files with tmp_path](../../modules/m03/tmp-path/README.md) and [Files and CSV Import](../../modules/m05/files-and-csv/README.md). The cases also need [Invalid Input and Negative Cases](../../modules/m02/negative-cases/README.md) and [Parametrized Tests](../../modules/m02/parametrization/README.md). The environment is active and the terminal is in the `stockroom` folder.

## Scenario

A shop is moving its inventory to Stockroom and sends its products in a CSV file with 800 rows, typed by several people over the years. The first version of the importer stopped in the middle, with an error that did not say where. The employee of the shop opened the file, corrected a row at random and tried again, many times.

What this person needs is a list: line 14, this problem; line 230, that problem. With it, one afternoon is enough to correct the file.

A colleague started the version that does this. It works for some problems and not for others, and it has only one test. You will complete the importer and leave it with a suite that keeps it working.

In this project you change code as well as tests. The importer of the package, `stockroom/importer.py`, is already complete, because the lessons use it. Do not open it before you finish: work in your own version, in the folder `start/code`.

## Requirements

The importer:

1. Refuses the whole file, with `ValueError`, when the header does not have exactly the columns `sku,name,quantity,reorder_point`. The version you received already does this.
2. Returns in `products` every good row, in the order of the file, including the ones after a bad row.
3. Returns in `problems` one text for each bad row, in the format `line 3: reason`. The number is the line that a text editor shows, so the header is line 1 and blank lines count.
4. Gives these reasons: the message of `Product` when a value breaks a rule, `quantity must be a whole number` or `reorder_point must be a whole number` when a cell is not one, `expected 4 columns` when a row has cells missing or too many, and `CAB-001 appears more than once` when a good row with the same SKU came before.
5. Continues to accept the invisible mark, called BOM, that some spreadsheets write at the start of the file. The encoding `utf-8-sig` takes care of it, so keep it.

The suite:

6. Has a valid file, a refused file and files with a bad row between two good ones.
7. Compares the products and the complete text of the problems.
8. Writes each file in `tmp_path`, inside the test, with `encoding="utf-8"`.
9. Passes on your importer and on the one of the package, and catches the eight planted defects.

You change only the files in `practice/m09/tested-csv-importer/start`. The ones in `acceptance` stay as they are.

## Getting started

The importer that you received, in `start/code/importer.py`:

```python
# practice/m09/tested-csv-importer/start/code/importer.py
"""Read products from a CSV file. Good rows are kept, and bad rows are reported."""
import csv
from dataclasses import dataclass

from stockroom.rules import Product

COLUMNS = ["sku", "name", "quantity", "reorder_point"]


@dataclass(frozen=True)
class Import:
    products: list
    problems: list


def read_products(path):
    """Return the valid products of the file and one problem for each bad row."""
    products, problems = [], []
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = csv.DictReader(file)
        if rows.fieldnames != COLUMNS:
            raise ValueError(f"{path.name} must have the columns {', '.join(COLUMNS)}")
        for number, row in enumerate(rows, start=2):
            try:
                products.append(_product(row))
            except ValueError as error:
                problems.append(f"line {number}: {error}")
    return Import(products, problems)


def _product(row):
    # TODO: rows with missing or extra cells, and a repeated SKU.
    return Product(row["sku"], row["name"],
                   int(row["quantity"]), int(row["reorder_point"]))
```

And its only test:

```python
# practice/m09/tested-csv-importer/start/test_importer.py
from stockroom.importer import read_products


def test_import(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(
        "sku,name,quantity,reorder_point\n"
        "CAB-001,USB cable,10,4\n"
        "mouse,Mouse,3,5\n",
        encoding="utf-8")
    result = read_products(path)
    assert len(result.products) == 1
    assert "sku" in result.problems[0]
```

1. Run your suite on your version of the importer. The option `--run` puts your file in the place of the one of the package, in a temporary copy. Plain `python -m pytest` would test the one of the package.

```bash
python practice/check.py m09/tested-csv-importer --run
```

2. Read the fixed tests in `practice/m09/tested-csv-importer/acceptance`. They are the agreement between you and the team about the behavior of the importer. This is one of them:

```python
# from practice/m09/tested-csv-importer/acceptance/test_acceptance.py
@pytest.mark.parametrize(("row", "problem"), [
    ("mouse,Mouse,3,5", "line 3: sku must look like ABC-123"),
    ("MOU-001,Mouse,three,5", "line 3: quantity must be a whole number"),
    ("MOU-001,Mouse,3,", "line 3: reorder_point must be a whole number"),
    ("MOU-001,Mouse,3", "line 3: expected 4 columns"),
    ("MOU-001,Mouse,3,5,9", "line 3: expected 4 columns"),
    ("CAB-001,Other,1,0", "line 3: CAB-001 appears more than once"),
])
def test_bad_row_between_good_ones(read, row, problem):
    result = read(f"{HEADER}CAB-001,Cabo único,10,4\n{row}\nKEY-001,Keyboard,1,2\n")
    assert [product.sku for product in result.products] == ["CAB-001", "KEY-001"]
    assert result.problems == [problem]
```

3. Choose one reason of requirement 4. Write a test for it in your suite, run it and see it fail. Then change the importer until it passes, and go on to the next one.
4. To discover what `csv.DictReader` returns for a row with missing or extra cells, put `print(row)` in the importer for a moment and write a test that fails. pytest shows the printed text next to the failure.
5. Leave the number of the line for the end, and look in the documentation of `csv` for the attribute `line_num`.

## Check your work

```bash
python practice/check.py m09/tested-csv-importer
```

The checker works in three steps, and stops at the first one that fails:

- It runs the acceptance tests on your importer.
- It runs your suite on your importer, and then on the one of the package.
- It plants eight defects in the importer of the package, one at a time, and runs your suite on each.

At the start, the first step fails, and the message shows which acceptance tests are missing. The checker cannot say whether your suite notices every mistake of the version you received, because only the acceptance tests look for some of them. For each requirement of the importer, check that you have a test of your own. The checker also cannot see whether the reasons help somebody who does not program. Read them as if you were the employee of the shop.

When everything is caught, compare with the [solution](solution/README.md).

## Rubric

| Criterion | Needs work | Good | Excellent |
|---|---|---|---|
| Order of the work | The importer was finished first and the tests came later | Each new behavior had a test that failed before | The commits or notes show each step: a red test, then the change |
| Files in the tests | The content is in another file, or the same large file serves every test | Each test writes the small file it needs | The one line that matters stands out from the rest |
| Checks | Only the number of products or of problems | Products and complete problems | One comparison shows what came in, what was left out and why |
| Importer | Several copies of the same check, or an `except Exception` | Each reason comes from one place | A reader follows one row from the file to one of the two lists without going back |
| Rules of the product | The importer checks again the format of the SKU or the limits | It uses the errors of `Product` | It catches only `ValueError`, and an unexpected error is still visible |

## Extensions

1. A name may have a line break inside quotes, so one row uses two lines of the file. Which number does your importer give to a problem in that row? Is it useful to the person?
2. A SKU appears twice, but the first row is refused because of its quantity. Should the second one be accepted? Decide, and write the test.
3. A row has text in both number cells. How many problems does the list have for that row? Write a test for the current behavior, and say what would change if the shop asked for all of them.

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
