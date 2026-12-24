# practice/m08/legacy-code/example/test_2_record.py
from stockroom.labels import label
from stockroom.rules import Product


def test_a_long_name_is_cut_and_ends_with_a_period():
    keyboard = Product("KEY-001", "Mechanical keyboard full size", quantity=10, reorder_point=2)
    assert label(keyboard) == "001 MECHANICAL KEYBOARD."
