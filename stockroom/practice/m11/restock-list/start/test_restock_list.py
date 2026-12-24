# practice/m11/restock-list/start/test_restock_list.py
from stockroom.rules import Product
from stockroom.stock import Stock


def test_restock_list():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
    assert len(stock.to_restock()) == 1
