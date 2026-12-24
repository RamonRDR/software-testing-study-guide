# practice/m11/restock-list/solution/test_restock_list.py
from stockroom.rules import Product
from stockroom.stock import Stock


def make_product(sku, quantity):
    """Return a product with reorder point 5. Its name does not matter here."""
    return Product(sku, f"Product {sku}", quantity=quantity, reorder_point=5)


def test_low_and_empty_products_come_in_sku_order():
    stock = Stock([
        make_product("PEN-001", quantity=0),
        make_product("CAB-001", quantity=6),
        make_product("MOU-001", quantity=5),
        make_product("HUB-001", quantity=1),
    ])
    assert stock.to_restock() == ["HUB-001", "MOU-001", "PEN-001"]


def test_nothing_low_gives_an_empty_list():
    stock = Stock([make_product("CAB-001", quantity=6)])
    assert stock.to_restock() == []
