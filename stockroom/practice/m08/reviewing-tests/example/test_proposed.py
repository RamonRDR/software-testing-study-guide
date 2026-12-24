# practice/m08/reviewing-tests/example/test_proposed.py
from stockroom.rules import Product, needs_restock
from stockroom.stock import Stock


def test_restock():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    for sku in stock.to_restock():
        assert needs_restock(stock.get(sku))
