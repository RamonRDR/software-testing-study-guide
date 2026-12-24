# practice/m05/contract-between-layers/start/test_stock_contract.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


@pytest.fixture
def stock():
    return Stock()


def test_repeated_sku_is_refused(stock):
    stock.add(CABLE)
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(CABLE)


def test_products_are_in_sku_order(stock):
    stock.add(MOUSE)
    stock.add(CABLE)
    assert stock.products() == [CABLE, MOUSE]


def test_refused_order_changes_nothing(stock):
    stock.add(CABLE)
    stock.add(MOUSE)
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.products() == [CABLE, MOUSE]
