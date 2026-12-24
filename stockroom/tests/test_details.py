"""Details that the planted defects of the projects and challenges depend on."""
import sqlite3
from contextlib import closing

import pytest

from stockroom.cli import main
from stockroom.database import SqliteStock
from stockroom.importer import read_products
from stockroom.rules import Product
from stockroom.stock import Stock

HEADER = "sku,name,quantity,reorder_point\n"
CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


@pytest.fixture
def database():
    with closing(sqlite3.connect(":memory:")) as connection:
        stock = SqliteStock(connection)
        stock.add(CABLE)
        stock.add(MOUSE)
        yield stock


def quantities(stock):
    return [product.quantity for product in stock.products()]


def test_a_change_reaches_only_its_sku_when_names_are_equal(database):
    database.add(Product("CAB-002", "USB cable", quantity=8, reorder_point=4))
    database.receive("CAB-002", 1)
    assert quantities(database) == [10, 9, 3]


def test_a_large_delivery_enters_in_full(database):
    database.receive("CAB-001", 500)
    assert quantities(database) == [510, 3]


def test_an_order_with_three_products_changes_all(database):
    database.add(Product("PEN-001", "USB drive", quantity=6, reorder_point=2))
    database.remove_all({"CAB-001": 1, "MOU-001": 1, "PEN-001": 1})
    assert quantities(database) == [9, 2, 5]


def test_an_empty_product_needs_restock():
    stock = Stock([Product("PEN-001", "USB drive", quantity=0, reorder_point=2)])
    assert stock.to_restock() == ["PEN-001"]


def test_a_corrected_row_is_kept_after_the_wrong_one(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(HEADER + "KEY-001,Keyboard,x,2\n\nKEY-001,Keyboard,1,2\nCAB-001,Cable,y,4\n",
                    encoding="utf-8")
    result = read_products(path)
    assert result.products == [Product("KEY-001", "Keyboard", quantity=1, reorder_point=2)]
    assert result.problems == ["line 2: quantity must be a whole number",
                               "line 5: quantity must be a whole number"]


def test_a_known_sku_alone_gives_exit_code_1(tmp_path, capsys):
    path = tmp_path / "products.csv"
    path.write_text(HEADER + "CAB-001,USB cable,10,4\n", encoding="utf-8")
    command = ["--db", str(tmp_path / "stock.db"), "import", str(path)]
    assert main(command) == 0
    capsys.readouterr()
    assert main(command) == 1
    assert capsys.readouterr().out == "0 products added\n"
