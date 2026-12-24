# practice/m10/fixture-options/test_fixtures.py
import sqlite3

import pytest

from stockroom.database import SqliteStock
from stockroom.mail import send_mail
from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock(cable):
    return Stock([cable])


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7


@pytest.fixture
def connection():
    connection = sqlite3.connect(":memory:")
    yield connection
    connection.close()


def test_add_to_the_database(connection, cable):
    stock = SqliteStock(connection)
    stock.add(cable)
    assert stock.products() == [cable]


@pytest.fixture(scope="module")
def products():
    return tuple(Product(f"CAB-{number:03}", "Cable", 10, 4) for number in range(500))


def test_all_products_are_kept(products):
    assert len(Stock(products).products()) == 500


@pytest.fixture(params=["memory", "database"])
def any_stock(request, connection):
    if request.param == "memory":
        return Stock()
    return SqliteStock(connection)


def test_a_new_stock_is_empty(any_stock):
    assert any_stock.products() == []


@pytest.fixture(autouse=True)
def no_mail_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)


def test_mail_needs_a_server():
    with pytest.raises(RuntimeError, match="set STOCKROOM_MAIL_HOST"):
        send_mail("ana@example.com", "subject", "text")
