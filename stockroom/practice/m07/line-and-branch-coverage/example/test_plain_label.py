# practice/m07/line-and-branch-coverage/example/test_plain_label.py
from stockroom.labels import label
from stockroom.rules import Product


def test_short_name_with_enough_stock_has_no_mark():
    mouse = Product("MOU-001", "Mouse", quantity=9, reorder_point=5)
    assert label(mouse) == "001 MOUSE"
