# practice/m02/from-rule-to-cases/start/test_to_restock.py
from stockroom.rules import Product
from stockroom.stock import Stock


def test_to_restock():
    stock = Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])
    assert stock.to_restock() == ["MOU-001"]
