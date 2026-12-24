# practice/m07/order-dependence/start/test_products.py
from stockroom.orders import decide_order
from stockroom.rules import Product, needs_restock

DEFAULTS = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}


def make_product(**changes):
    """Return a product with the default values, except for the changes."""
    DEFAULTS.update(changes)
    return Product(**DEFAULTS)


def test_empty_product_needs_restock():
    assert needs_restock(make_product(quantity=0)) is True


def test_order_without_stock_waits():
    product = make_product()
    assert decide_order(product, 1, paid=False, backorder_allowed=True) == "backorder"


def test_order_for_all_units_ships():
    product = make_product(quantity=10)
    assert decide_order(product, 10, paid=True, backorder_allowed=False) == "ship"


def test_default_product_does_not_need_restock():
    assert needs_restock(make_product()) is False
