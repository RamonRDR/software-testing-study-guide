# practice/m09/stock-rules-suite/start/test_stock_rules.py
from stockroom.rules import Product, needs_restock, receive, remove


def test_receive():
    product = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(product, 5).quantity > 10


def test_remove():
    product = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(product, 5).quantity == 5


def test_restock():
    assert needs_restock(Product("MOU-001", "Mouse", quantity=0, reorder_point=5))
