# practice/m03/data-factories/example/test_factory.py
from stockroom.rules import Product, needs_restock, receive


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


def test_receive_adds_units():
    assert receive(make_product(quantity=2), 5).quantity == 7


def test_one_unit_above_the_reorder_point_does_not_need_restock():
    assert needs_restock(make_product(quantity=5, reorder_point=4)) is False
