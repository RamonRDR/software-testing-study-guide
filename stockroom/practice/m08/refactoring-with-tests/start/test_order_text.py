# practice/m08/refactoring-with-tests/start/test_order_text.py
from stockroom.rules import Product


def order_text(ps):
    t = ""
    for p in ps:
        if p.quantity <= p.reorder_point:
            if p.reorder_point * 2 - p.quantity == 1:
                t = t + p.sku + ": 1 unit\n"
            else:
                t = t + p.sku + ": " + str(p.reorder_point * 2 - p.quantity) + " units\n"
    return t


PRODUCTS = [
    Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=1),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
]


def test_each_low_product_has_a_line():
    assert order_text(PRODUCTS) == "KEY-001: 1 unit\nMOU-001: 7 units\n"


def test_nothing_low_gives_an_empty_text():
    assert order_text(PRODUCTS[:1]) == ""
