# practice/m05/command-line-tests/solution/test_refused_command.py
import subprocess
import sys

from stockroom.cli import main


def test_unknown_product_is_refused(tmp_path, capsys):
    code = main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"])
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == "error: KEY-001 is not in the stock\n"
    assert code == 1


def test_the_process_ends_with_the_code_of_the_command(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom",
         "--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"],
        capture_output=True, text=True, encoding="utf-8")
    assert result.returncode == 1
