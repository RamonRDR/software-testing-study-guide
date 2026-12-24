# practice/m03/data-factories/start/test_products.py
from stockroom.forecast import days_left
from stockroom.rules import Product, needs_restock, remove


def make_product():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_product_at_its_reorder_point_needs_restock():
    assert needs_restock(remove(make_product(), 7)) is True


def test_days_left_can_end_in_half_a_day():
    assert days_left(make_product(), 2) == 5
