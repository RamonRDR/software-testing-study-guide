# practice/m10/configuration-options/full/test_stock.py
from stockroom.rules import Product
from stockroom.stock import Stock


def test_a_full_stock_needs_nothing():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert Stock([cable]).to_restock() == []
