# practice/m02/parametrization/example/test_loop.py
from stockroom.rules import Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_remove_leaves_the_rest():
    # Two expectations are wrong on purpose: 3 leaves 7, and 10 leaves 0.
    for amount, left in [(1, 9), (3, 8), (10, 1)]:
        assert remove(CABLE, amount).quantity == left
