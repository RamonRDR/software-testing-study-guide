# practice/m03/data-factories/solution/test_products.py
from stockroom.forecast import days_left
from stockroom.rules import Product, needs_restock


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


def test_product_at_its_reorder_point_needs_restock():
    assert needs_restock(make_product(quantity=4, reorder_point=4)) is True


def test_days_left_can_end_in_half_a_day():
    assert days_left(make_product(quantity=7), 2) == 3.5
