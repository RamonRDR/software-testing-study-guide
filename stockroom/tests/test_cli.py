import runpy
import sys

import pytest

from stockroom.cli import main

CSV = "sku,name,quantity,reorder_point\nMOU-001,Mouse,3,5\nCAB-001,USB cable,10,4\n"


@pytest.fixture
def run(tmp_path, capsys):
    """Run a command on one database. Return the code, the output and the errors."""
    def run(*arguments):
        code = main(["--db", str(tmp_path / "stock.db"), *arguments])
        return code, *capsys.readouterr()
    return run


@pytest.fixture
def csv_file(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(CSV, encoding="utf-8")
    return path


def test_import_and_list(run, csv_file):
    assert run("import", str(csv_file)) == (0, "2 products added\n", "")
    assert run("list") == (0, "CAB-001     10  USB cable\nMOU-001      3  Mouse  restock\n", "")


def test_import_reports_problems_and_keeps_the_good_rows(run, csv_file):
    run("import", str(csv_file))
    csv_file.write_text(CSV + "KEY-001,Keyboard,1,2\nbad,Bad,1,1\n", encoding="utf-8")
    assert run("import", str(csv_file)) == (
        1, "1 products added\n",
        "line 5: sku must look like ABC-123\n"
        "MOU-001 is already in the stock\nCAB-001 is already in the stock\n")


def test_receive_and_remove(run, csv_file):
    run("import", str(csv_file))
    assert run("receive", "CAB-001", "5") == (0, "CAB-001 now has 15 units\n", "")
    assert run("remove", "CAB-001", "15") == (0, "CAB-001 now has 0 units\n", "")


@pytest.mark.parametrize(("arguments", "message"), [
    (["remove", "MOU-001", "4"], "MOU-001 has 3 units, cannot remove 4"),
    (["receive", "KEY-001", "1"], "KEY-001 is not in the stock"),
    (["remove", "MOU-001", "0"], "amount must be at least 1"),
])
def test_refused_operation(run, csv_file, arguments, message):
    run("import", str(csv_file))
    assert run(*arguments) == (1, "", f"error: {message}\n")


def test_missing_file(run, tmp_path):
    code, output, errors = run("import", str(tmp_path / "missing.csv"))
    assert (code, output) == (1, "")
    assert "missing.csv" in errors


def test_wrong_usage_exits_with_2(run, capsys):
    with pytest.raises(SystemExit) as error:
        run("remove", "CAB-001", "many")
    assert error.value.code == 2
    assert "invalid int value: 'many'" in capsys.readouterr().err


def test_run_as_a_module(tmp_path, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["stockroom", "--db", str(tmp_path / "stock.db"), "list"])
    with pytest.raises(SystemExit) as error:
        runpy.run_module("stockroom", run_name="__main__")
    assert error.value.code == 0
