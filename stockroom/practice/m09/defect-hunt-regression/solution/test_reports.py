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
