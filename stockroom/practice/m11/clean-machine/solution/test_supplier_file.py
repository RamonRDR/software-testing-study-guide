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
