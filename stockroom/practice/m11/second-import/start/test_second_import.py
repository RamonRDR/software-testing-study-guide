# practice/m11/second-import/start/test_second_import.py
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


def test_first_import(import_rows):
    assert import_rows("CAB-001,USB cable,10,4") == (0, "1 products added\n", "")
