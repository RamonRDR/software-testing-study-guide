# practice/m05/reliable-integration/example/test_list.py
import subprocess
import sys

import pytest

from stockroom.cli import main


def test_list_in_this_process(tmp_path, capsys):
    assert main(["--db", str(tmp_path / "stock.db"), "list"]) == 0
    assert capsys.readouterr().out == ""


@pytest.mark.slow
def test_list_in_a_new_process(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), "list"],
        capture_output=True, text=True, encoding="utf-8", timeout=30)
    assert (result.returncode, result.stdout) == (0, "")
