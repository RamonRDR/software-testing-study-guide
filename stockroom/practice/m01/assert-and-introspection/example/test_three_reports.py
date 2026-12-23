# practice/m01/assert-and-introspection/example/test_three_reports.py
from stockroom.rules import Product, remove

# The three expectations are wrong on purpose: the lesson compares the reports.


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_result_kept_in_a_variable():
    is_right = remove(make_cable(), 3).quantity == 8
    assert is_right


def test_comparison_in_the_assert():
    left = remove(make_cable(), 3)
    assert left.quantity == 8


def test_whole_product():
    left = remove(make_cable(), 3)
    assert left == Product("CAB-001", "USB cable", quantity=8, reorder_point=4)
