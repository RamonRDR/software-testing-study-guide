# practice/m10/integration-patterns/test_patterns.py
import sqlite3
import subprocess
import sys
from contextlib import closing

import pytest
from fastapi.testclient import TestClient

from stockroom.api import create_app
from stockroom.cli import main
from stockroom.database import SqliteStock
from stockroom.importer import read_products
from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


@pytest.fixture
def database():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteStock(connection)


def test_products_come_in_sku_order(database):
    database.add(MOUSE)
    database.add(CABLE)
    assert database.products() == [CABLE, MOUSE]


def test_received_units_are_saved(tmp_path):
    path = tmp_path / "stock.db"
    with closing(sqlite3.connect(path)) as connection:
        stock = SqliteStock(connection)
        stock.add(CABLE)
        stock.receive("CAB-001", 5)
    with closing(sqlite3.connect(path)) as connection:
        assert SqliteStock(connection).get("CAB-001").quantity == 15


def test_a_failed_removal_changes_nothing(database):
    database.add(CABLE)
    database.add(MOUSE)
    with pytest.raises(InsufficientStock):
        database.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert database.products() == [CABLE, MOUSE]


def test_a_bad_row_is_reported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text("sku,name,quantity,reorder_point\n"
                    "CAB-001,USB cable,10,4\n"
                    "MOU-001,Mouse,many,5\n", encoding="utf-8")
    result = read_products(path)
    assert result.products == [CABLE]
    assert result.problems == ["line 3: quantity must be a whole number"]


def test_a_refused_command(tmp_path, capsys):
    code = main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"])
    output = capsys.readouterr()
    assert (code, output.out) == (1, "")
    assert output.err == "error: KEY-001 is not in the stock\n"


@pytest.mark.slow
def test_the_program_starts(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), "list"],
        capture_output=True, text=True, encoding="utf-8", timeout=30)
    assert (result.returncode, result.stdout, result.stderr) == (0, "", "")


def test_an_order_above_the_stock_answers_409():
    client = TestClient(create_app(Stock([CABLE])))
    response = client.post("/products/CAB-001/removals", json={"amount": 11})
    assert response.status_code == 409
    assert response.json() == {"detail": "CAB-001 has 10 units, cannot remove 11"}


@pytest.fixture(params=["memory", "database"])
def stock(request):
    if request.param == "memory":
        yield Stock()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteStock(connection)


def test_a_repeated_sku_is_refused(stock):
    stock.add(CABLE)
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(CABLE)
