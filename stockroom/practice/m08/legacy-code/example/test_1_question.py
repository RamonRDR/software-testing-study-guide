# practice/m08/legacy-code/example/test_1_question.py
from stockroom.labels import label
from stockroom.rules import Product


def test_what_happens_to_a_long_name():
    keyboard = Product("KEY-001", "Mechanical keyboard full size", quantity=10, reorder_point=2)
    assert label(keyboard) == "?"
