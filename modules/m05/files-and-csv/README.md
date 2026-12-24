# Files and CSV Import

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Test an importer with valid, malformed and partially valid files

## Prerequisites

[Choosing the Test Level](../choosing-the-level/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A CSV file is a text file with one record per line and commas between the values. People edit it by hand and in spreadsheets, so an importer receives files with mistakes. There are three kinds of file to test:

- Valid: every row becomes a product.
- Malformed: the file as a whole makes no sense, for example because a column is missing. The importer refuses it with an error.
- Partially valid: some rows are good and others are not. This kind is easy to forget in the tests.

For a partially valid file, the importer needs a decision. In Stockroom, `read_products(path)` keeps the good rows and reports the others. It returns an object with two lists: `products`, and `problems`, with the line and the reason of each bad row. A test must look at both. If a good row disappears without a problem in the list, nobody will know.

## Examples

Each test writes its own file, so the reader sees the content and the expected result together:

```python
# practice/m05/files-and-csv/example/test_import.py
import pytest

from stockroom.importer import read_products
from stockroom.rules import Product

HEADER = "sku,name,quantity,reorder_point\n"


@pytest.fixture
def csv_file(tmp_path):
    return tmp_path / "products.csv"


def test_valid_file(csv_file):
    csv_file.write_text(HEADER + "CAB-001,USB cable,10,4\n", encoding="utf-8")
    result = read_products(csv_file)
    assert result.products == [Product("CAB-001", "USB cable", quantity=10, reorder_point=4)]
    assert result.problems == []


def test_file_with_missing_columns_is_refused(csv_file):
    csv_file.write_text("sku,name\nCAB-001,USB cable\n", encoding="utf-8")
    with pytest.raises(ValueError, match="products.csv must have the columns"):
        read_products(csv_file)


def test_row_with_a_bad_quantity_is_reported(csv_file):
    csv_file.write_text(HEADER + "MOU-001,Mouse,three,5\n", encoding="utf-8")
    result = read_products(csv_file)
    assert result.products == []
    assert result.problems == ["line 2: quantity must be a whole number"]
```

```bash
python -m pytest -q practice/m05/files-and-csv/example
```

## Expected results

```text
$ python -m pytest -q practice/m05/files-and-csv/example
...                                                                      [100%]
3 passed in 0.02s
```

In the last test, the problem is on line 2, because line 1 is the header. The number is part of the result: a person uses it to find and correct the row.

## Common errors

Keeping the test file in a folder far from the test: the reader has to open two files to understand one case. Checking only how many products came in: it does not say which. Using only one bad row, at the end of the file: the test does not show what happens to the rows after it. Leaving out the header when writing the file: the importer refuses the whole file, for a reason that is not the one under test.

## Safety

Never use a real file of a company or of customers as an example. Write a few invented rows that show the same problem.

## Guided activity

This test already has a partially valid file:

```python
# practice/m05/files-and-csv/start/test_partial_file.py
from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


def test_bad_row_is_reported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(
        HEADER
        + "CAB-001,USB cable,10,4\n"
        + "MOU-001,Mouse,three,5\n",
        encoding="utf-8")
    result = read_products(path)
    assert len(result.products) == 1
    assert len(result.problems) == 1
```

Even so, the checker plants three defects, and the test misses all of them:

```bash
python practice/check.py m05/files-and-csv
```

Change the file and the expected result until the three are found. Think about where the bad row should be, what the person who receives the problem needs to read, and what must happen when a SKU appears twice in the file. Compare with the [answer](../answers/README.md#files-and-csv-import).

## Summary

Test an importer with a valid file, a malformed one and a partially valid one. In the last, put the bad rows between good ones, and compare both what came in and what was reported.

## Navigation

[Guide](../../../README.md) · [Previous: Choosing the Test Level](../choosing-the-level/README.md) · [Next: An Isolated SQLite Database](../sqlite-isolation/README.md)
