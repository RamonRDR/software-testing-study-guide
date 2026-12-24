# practice/m08/reviewing-tests/example/test_nonsense.py
from stockroom.rules import Product
from stockroom.stock import Stock


def test_restock():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    for sku in stock.to_restock():
        # Nonsense on purpose: this must fail, if it runs.
        assert sku == "banana"
