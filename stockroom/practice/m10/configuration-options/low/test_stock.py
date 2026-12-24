# practice/m10/configuration-options/low/test_stock.py
# The folder "full" has a file with this same name.
from stockroom.rules import Product
from stockroom.stock import Stock


def test_a_low_stock_needs_cables():
    cable = Product("CAB-001", "USB cable", quantity=2, reorder_point=4)
    assert Stock([cable]).to_restock() == ["CAB-001"]
