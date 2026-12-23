# practice/m02/invariants-and-properties/example/test_total.py
from stockroom.rules import Product
from stockroom.stock import Stock


def total(stock):
    return sum(product.quantity for product in stock.products())


def test_remove_all_lowers_the_total_by_the_units_taken():
    for cables in range(1, 11):
        for mice in range(1, 4):
            stock = Stock([
                Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
                Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
            ])
            stock.remove_all({"CAB-001": cables, "MOU-001": mice})
            assert total(stock) == 13 - (cables + mice), f"{cables} cables, {mice} mice"
