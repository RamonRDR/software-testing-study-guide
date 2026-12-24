# practice/m06/debugging-with-pdb/example/test_orders_stopped.py
from stockroom.rules import Product, needs_restock

PRODUCTS = [
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
]


def units_to_order(products):
    """For each low product, order up to twice its reorder point."""
    orders = {}
    units = 0
    for product in products:
        if needs_restock(product):
            breakpoint()
            units += product.reorder_point * 2 - product.quantity
            orders[product.sku] = units
    return orders


def test_each_product_has_its_own_units():
    orders = units_to_order(PRODUCTS)
    assert orders == {"KEY-001": 3, "MOU-001": 7}
