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
