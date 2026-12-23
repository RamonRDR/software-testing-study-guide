# practice/m01/arrange-act-assert/solution/test_remove_all.py
from stockroom.rules import Product
from stockroom.stock import Stock


def test_remove_all_takes_from_each_product():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])

    stock.remove_all({"CAB-001": 4, "MOU-001": 2})

    assert stock.get("CAB-001").quantity == 6
    assert stock.get("MOU-001").quantity == 1
