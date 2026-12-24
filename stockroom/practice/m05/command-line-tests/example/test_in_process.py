# practice/m05/command-line-tests/example/test_in_process.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.cli import main
from stockroom.database import SqliteStock
from stockroom.rules import Product


@pytest.fixture
def db(tmp_path):
    path = str(tmp_path / "stock.db")
    with closing(sqlite3.connect(path)) as connection:
        SqliteStock(connection).add(
            Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    return path


def test_receive_shows_the_new_quantity(db, capsys):
    code = main(["--db", db, "receive", "CAB-001", "5"])
    captured = capsys.readouterr()
    assert captured.out == "CAB-001 now has 15 units\n"
    assert captured.err == ""
    assert code == 0
