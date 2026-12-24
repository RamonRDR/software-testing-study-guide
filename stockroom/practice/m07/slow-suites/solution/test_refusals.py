# practice/m07/slow-suites/solution/test_refusals.py
import subprocess
import sys

import pytest

from stockroom.cli import main


@pytest.fixture
def run(tmp_path, capsys):
    """Run a command in this process. Return its code, output and errors."""
    def run(*arguments):
        code = main(["--db", str(tmp_path / "stock.db"), *arguments])
        return code, *capsys.readouterr()
    return run


def test_list_of_an_empty_stock(run):
    assert run("list") == (0, "", "")


def test_remove_refuses_an_unknown_product(run):
    assert run("remove", "KEY-001", "1") == (1, "", "error: KEY-001 is not in the stock\n")


def test_receive_refuses_an_unknown_product(run):
    assert run("receive", "KEY-001", "1") == (1, "", "error: KEY-001 is not in the stock\n")


def test_the_process_ends_with_the_code_of_the_command(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"),
         "remove", "KEY-001", "1"], capture_output=True, timeout=30)
    assert result.returncode == 1
