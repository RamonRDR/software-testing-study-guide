# practice/m04/too-many-mocks/example/test_versions.py
from unittest.mock import Mock

import pytest

from stockroom.rules import Product, needs_restock
from stockroom.stock import Stock

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def first_version(stock):
    """Return the names of the products that need restock."""
    return [stock.get(sku).name for sku in stock.to_restock()]


def second_version(stock):
    """The same result, reading the products only once."""
    return [p.name for p in stock.products() if needs_restock(p)]


@pytest.mark.parametrize("low_names", [first_version, second_version])
def test_with_a_mock(low_names):
    stock = Mock()
    stock.to_restock.return_value = ["MOU-001"]
    stock.get.return_value = MOUSE
    assert low_names(stock) == ["Mouse"]
    stock.to_restock.assert_called_once_with()
    stock.get.assert_called_once_with("MOU-001")


@pytest.mark.parametrize("low_names", [first_version, second_version])
def test_with_a_real_stock(low_names):
    assert low_names(Stock([CABLE, MOUSE])) == ["Mouse"]
