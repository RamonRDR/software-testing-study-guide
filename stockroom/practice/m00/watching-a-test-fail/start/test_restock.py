# practice/m00/watching-a-test-fail/start/test_restock.py
from stockroom.rules import Product, needs_restock


def test_low_stock_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=1, reorder_point=4)
    assert needs_restock(cable) is True
