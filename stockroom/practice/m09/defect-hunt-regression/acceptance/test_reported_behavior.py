# practice/m09/defect-hunt-regression/acceptance/test_reported_behavior.py
"""Fixed tests for your code. Read them only after you finish your own tests."""
import pytest

from stockroom.cli import main

HEADER = "sku,name,quantity,reorder_point\n"
CABLES = HEADER + "CAB-001,USB cable,10,4\nCAB-002,USB cable,8,4\n"


@pytest.fixture
def run(tmp_path, capsys):
    def run(*arguments):
        code = main(["--db", str(tmp_path / "stock.db"), *arguments])
        return code, *capsys.readouterr()
    return run


@pytest.fixture
def import_text(run, tmp_path):
    def import_text(text):
        path = tmp_path / "delivery.csv"
        path.write_text(text, encoding="utf-8")
        return run("import", str(path))
    return import_text


def test_report_1(import_text, run):
    text = HEADER + "HUB-001,USB hub,,3\nHUB-001,USB hub,7,3\nHUB-001,USB hub,9,3\n"
    assert import_text(text) == (
        1, "1 products added\n",
        "line 2: quantity must be a whole number\nline 4: HUB-001 appears more than once\n")
    assert run("list")[1] == "HUB-001      7  USB hub\n"


@pytest.mark.parametrize(("command", "left"), [("receive", 13), ("remove", 7)])
def test_report_2(import_text, run, command, left):
    import_text(CABLES)
    run(command, "CAB-001", "3")
    assert run("list")[1] == f"CAB-001  {left:>5}  USB cable\nCAB-002      8  USB cable\n"


def test_report_3(import_text):
    import_text(CABLES)
    code, output, errors = import_text(CABLES)
    assert (code, output) == (1, "0 products added\n")
    assert errors == "CAB-001 is already in the stock\nCAB-002 is already in the stock\n"


def test_report_4(import_text, run):
    import_text(HEADER + "MOU-001,Mouse,5,5\nPEN-001,USB drive,6,5\n")
    assert run("list")[1] == "MOU-001      5  Mouse  restock\nPEN-001      6  USB drive\n"
