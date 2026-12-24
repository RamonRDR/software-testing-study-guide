# practice/m11/command-refactor/acceptance/test_one_function.py
"""Fixed tests: the behavior stays, and the repeated text exists only once."""
from pathlib import Path

import stockroom.cli
from stockroom.cli import main


def test_both_commands_still_work(tmp_path, capsys):
    path = tmp_path / "products.csv"
    path.write_text("sku,name,quantity,reorder_point\nCAB-001,USB cable,10,4\n",
                    encoding="utf-8")
    database = ["--db", str(tmp_path / "stock.db")]
    codes = [main([*database, *arguments]) for arguments in (
        ["import", str(path)], ["receive", "CAB-001", "5"], ["remove", "CAB-001", "8"])]
    assert codes == [0, 0, 0]
    assert capsys.readouterr().out == (
        "1 products added\nCAB-001 now has 15 units\nCAB-001 now has 7 units\n")


def test_the_message_is_written_in_one_place():
    source = Path(stockroom.cli.__file__).read_text(encoding="utf-8")
    assert source.count("now has") == 1
