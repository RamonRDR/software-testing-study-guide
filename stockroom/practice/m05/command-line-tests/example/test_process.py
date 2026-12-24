# practice/m05/command-line-tests/example/test_process.py
import subprocess
import sys


def test_list_of_an_empty_stock(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), "list"],
        capture_output=True, text=True, encoding="utf-8")
    assert (result.returncode, result.stdout, result.stderr) == (0, "", "")
