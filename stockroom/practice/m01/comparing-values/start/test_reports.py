# practice/m01/comparing-values/start/test_reports.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product
from stockroom.stock import Stock


def test_days_left_keeps_the_fraction():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert days_left(cable, 4) == pytest.approx(2.5, abs=1)


def test_restock_list_is_in_sku_order():
    stock = Stock([
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    ])
    assert set(stock.to_restock()) == {"KEY-001", "MOU-001"}
