# practice/m07/slow-suites/start/test_refusals.py
import subprocess
import sys

import pytest


@pytest.fixture
def run(tmp_path):
    """Run a command in a new process. Return its code, output and errors."""
    def run(*arguments):
        result = subprocess.run(
            [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), *arguments],
            capture_output=True, text=True, encoding="utf-8", timeout=30)
        return result.returncode, result.stdout, result.stderr
    return run


def test_list_of_an_empty_stock(run):
    assert run("list") == (0, "", "")


@pytest.mark.skip(reason="slow")
def test_remove_refuses_an_unknown_product(run):
    assert run("remove", "KEY-001", "1") == (1, "", "error: KEY-001 is not in the stock\n")


@pytest.mark.skip(reason="slow")
def test_receive_refuses_an_unknown_product(run):
    assert run("receive", "KEY-001", "1") == (1, "", "error: KEY-001 is not in the stock\n")
