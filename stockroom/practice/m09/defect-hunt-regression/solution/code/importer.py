# practice/m09/defect-hunt-regression/solution/code/importer.py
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
