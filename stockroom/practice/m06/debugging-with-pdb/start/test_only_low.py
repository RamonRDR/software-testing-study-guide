# practice/m06/debugging-with-pdb/start/test_only_low.py
from stockroom.rules import Product
from stockroom.stock import Stock


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("HUB-001", "USB hub", quantity=9, reorder_point=3),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=5, reorder_point=5),
    ])


def only_low(stock, skus):
    """Return the SKUs that need restock, in the same order."""
    low = stock.to_restock()
    for sku in skus:
        if sku not in low:
            skus.remove(sku)
    return skus


def test_only_the_low_products_stay():
    skus = ["CAB-001", "HUB-001", "KEY-001", "MOU-001"]
    assert only_low(make_stock(), skus) == ["KEY-001", "MOU-001"]
