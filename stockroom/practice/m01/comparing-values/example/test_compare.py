# practice/m01/comparing-values/example/test_compare.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product
from stockroom.stock import Stock

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def test_days_left_keeps_the_fraction():
    assert days_left(CABLE, 3) == pytest.approx(3.33, abs=0.01)


def test_products_come_in_sku_order():
    stock = Stock([MOUSE, CABLE])
    assert stock.products() == [CABLE, MOUSE]


def test_receive_changes_only_one_product():
    stock = Stock([MOUSE, CABLE])
    stock.receive("CAB-001", 5)
    quantities = {product.sku: product.quantity for product in stock.products()}
    assert quantities == {"MOU-001": 3, "CAB-001": 15}
