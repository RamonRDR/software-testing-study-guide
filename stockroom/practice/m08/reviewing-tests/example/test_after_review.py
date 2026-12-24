# practice/m08/reviewing-tests/example/test_after_review.py
from stockroom.rules import Product
from stockroom.stock import Stock


def test_only_the_low_product_is_in_the_restock_list():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
    assert stock.to_restock() == ["MOU-001"]
