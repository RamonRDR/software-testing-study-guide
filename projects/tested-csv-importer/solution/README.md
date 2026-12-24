# Tested CSV Importer: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

The importer, in `solution/code/importer.py`. It is the same as the one of the package:

```python
# practice/m09/tested-csv-importer/solution/code/importer.py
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
    products, problems, seen = [], [], set()
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = csv.DictReader(file)
        if rows.fieldnames != COLUMNS:
            raise ValueError(f"{path.name} must have the columns {', '.join(COLUMNS)}")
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
    return Import(products, problems)


def _product(row):
    # DictReader fills missing cells with None and keeps extra ones under None.
    if None in row or None in row.values():
        raise ValueError(f"expected {len(COLUMNS)} columns")
    return Product(row["sku"], row["name"],
                   _whole_number("quantity", row["quantity"]),
                   _whole_number("reorder_point", row["reorder_point"]))


def _whole_number(field, text):
    try:
        return int(text)
    except ValueError:
        raise ValueError(f"{field} must be a whole number") from None
```

And its suite:

```python
# practice/m09/tested-csv-importer/solution/test_importer.py
import pytest

from stockroom.importer import read_products
from stockroom.rules import Product

HEADER = "sku,name,quantity,reorder_point\n"
CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
KEYBOARD = Product("KEY-001", "Keyboard", quantity=1, reorder_point=2)


@pytest.fixture
def path(tmp_path):
    return tmp_path / "products.csv"


def test_every_row_of_a_valid_file_becomes_a_product(path):
    path.write_text(HEADER + "CAB-001,USB cable,10,4\nKEY-001,Keyboard,1,2\n",
                    encoding="utf-8")
    result = read_products(path)
    assert result.products == [CABLE, KEYBOARD]
    assert result.problems == []


@pytest.mark.parametrize("header", [
    pytest.param("sku,name,quantity\n", id="missing column"),
    pytest.param("name,sku,quantity,reorder_point\n", id="other order"),
])
def test_a_file_with_other_columns_is_refused(path, header):
    path.write_text(header, encoding="utf-8")
    with pytest.raises(ValueError, match="products.csv must have the columns"):
        read_products(path)


@pytest.mark.parametrize(("row", "problem"), [
    pytest.param("mouse,Mouse,3,5",
                 "line 3: sku must look like ABC-123", id="rule of the product"),
    pytest.param("MOU-001,Mouse,three,5",
                 "line 3: quantity must be a whole number", id="quantity in words"),
    pytest.param("MOU-001,Mouse,3,5.5",
                 "line 3: reorder_point must be a whole number", id="fraction"),
    pytest.param("MOU-001,Mouse,3", "line 3: expected 4 columns", id="missing cell"),
    pytest.param("MOU-001,Mouse,3,5,9", "line 3: expected 4 columns", id="extra cell"),
    pytest.param("CAB-001,Other cable,1,0",
                 "line 3: CAB-001 appears more than once", id="repeated sku"),
])
def test_a_bad_row_is_reported_and_its_neighbors_stay(path, row, problem):
    path.write_text(f"{HEADER}CAB-001,USB cable,10,4\n{row}\nKEY-001,Keyboard,1,2\n",
                    encoding="utf-8")
    result = read_products(path)
    assert result.products == [CABLE, KEYBOARD]
    assert result.problems == [problem]


def test_each_bad_row_has_the_line_that_an_editor_shows(path):
    path.write_text(HEADER + "mouse,Mouse,3,5\n\nKEY-001,Keyboard,one,2\n",
                    encoding="utf-8")
    assert read_products(path).problems == [
        "line 2: sku must look like ABC-123",
        "line 4: quantity must be a whole number",
    ]
```

## Expected result

```text
$ python practice/check.py m09/tested-csv-importer --solution
Acceptance tests that pass on your code: 10
Tests that pass on the correct code: 10
caught  m07-import-accepts-other-columns: a file with other columns is not refused
caught  m07-import-ignores-missing-cells: a row with a missing cell stops the import
caught  m09-import-accepts-extra-cells: a row with too many cells is accepted
caught  m09-import-hides-the-field: the problem does not say which column is wrong
caught  m09-import-loses-the-reason: the problem has the line but not the reason
caught  import-reports-wrong-line: the line number of a problem is one less
caught  import-stops-at-first-problem: the rows after the first problem are lost
caught  import-keeps-repeated-sku: a repeated SKU in the file is not reported
Planted defects caught: 8 of 8
This does not prove that the suite is complete.
```

The first line counts the acceptance tests on your importer. The second counts your own tests, so your number may be different.

## Decisions

**The number of the line comes from the reader.** The version you received counted the rows with `enumerate`. `csv.DictReader` skips blank lines, so after the first blank line every number was too small, and the person would correct the wrong row. `rows.line_num` counts the lines of the file that were already read. None of the planted defects has this mistake, but an acceptance test does look for it, and so does the last test of the suite.

**`None` shows the wrong number of cells.** For a row that is too short, `DictReader` fills the missing cells with `None`. For a row that is too long, it keeps the extra cells in a list, under the key `None`. That is why one line checks both `None in row`, the keys, and `None in row.values()`. In the version you received, a short row ended the program with a `TypeError`, and a long one was accepted without a word.

**The importer does not repeat the rules.** The format of the SKU and the limits of the numbers belong to `Product`. The importer adds only what `Product` cannot know: the line, the number of cells, the conversion from text and the repeated SKU. `int("three")` already raises `ValueError`, but its message speaks of "invalid literal", which means nothing to the employee of the shop. `_whole_number` exchanges it for one with the name of the column.

**Only `ValueError` is caught.** Every problem of a row arrives as a `ValueError`. With `except Exception`, a typing mistake in the importer would become a "problem" of each row, and the shop would look for errors in a correct file.

**The bad row is between two good ones.** With the bad row at the end, the defect `import-stops-at-first-problem` would pass. The row before it is needed too: it makes a repeated SKU possible, and it shows that the products already accepted stay.

**Alternatives refused:**

- One file with all the problems. It is closer to the real one, but when it fails you must discover which of the rows is responsible.
- Checking with `"quantity" in problems[0]`. It accepts a wrong line number and a reason without a sense.
- Stopping at the first problem, with an exception. It is simpler, and it is exactly what made the shop waste its time.

## Extensions

These three tests describe details that the requirements leave open. They pass on the importer of the solution:

```python
# practice/m09/tested-csv-importer/extension/test_details.py
import pytest

from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


@pytest.fixture
def path(tmp_path):
    return tmp_path / "products.csv"


def test_a_name_with_a_line_break_uses_two_lines(path):
    path.write_text(HEADER + 'MOU-001,"Mouse\nwith cable",three,5\n', encoding="utf-8")
    assert read_products(path).problems == ["line 3: quantity must be a whole number"]


def test_a_refused_row_does_not_reserve_its_sku(path):
    path.write_text(HEADER + "CAB-001,USB cable,ten,4\nCAB-001,USB cable,10,4\n",
                    encoding="utf-8")
    result = read_products(path)
    assert [product.quantity for product in result.products] == [10]
    assert result.problems == ["line 2: quantity must be a whole number"]


def test_a_row_with_two_problems_reports_the_first(path):
    path.write_text(HEADER + "MOU-001,Mouse,three,five\n", encoding="utf-8")
    assert read_products(path).problems == ["line 2: quantity must be a whole number"]
```

**1. A name with a line break.** The row starts on line 2 and ends on line 3. `line_num` gives the last line that was read, so the problem says line 3. The person lands inside the right record, one line below its start. For this shop, that is enough. If names with line breaks were common, the importer could remember the line where each row starts.

**2. A refused row does not reserve its SKU.** The solution adds a SKU to `seen` only when the product is accepted. The text of requirement 4 says "a good row with the same SKU", so the second row comes in. The opposite decision would report two problems, and the second would disappear as soon as the first was corrected.

**3. One problem for each row.** The first error stops the creation of the product, so the list has one problem, that of the quantity. After the correction, the next run shows the other. To report both, the importer would have to convert the two cells, keep the errors and only then create the product. `Product` would also have to report more than one rule at a time. It is a fair request, but it is a new requirement: first change the acceptance tests with the team, and then the code.

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
