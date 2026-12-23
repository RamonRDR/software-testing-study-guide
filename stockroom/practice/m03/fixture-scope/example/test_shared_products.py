# practice/m03/fixture-scope/example/test_shared_products.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture(scope="module")
def products():
    return (Product("CAB-001", "USB cable", quantity=10, reorder_point=4),)


@pytest.fixture
def stock(products):
    return Stock(products)


def test_receive_adds_units(stock):
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7
