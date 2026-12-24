# practice/m09/defect-hunt-regression/start/test_reports.py
"""Regression tests for the reports of the week. Name each one after the rule."""
import pytest

from stockroom.cli import main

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
