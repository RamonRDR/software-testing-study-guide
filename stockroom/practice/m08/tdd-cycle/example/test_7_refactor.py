# practice/m08/tdd-cycle/example/test_7_refactor.py
# The first units of each discount and its percent, from the largest down.
DISCOUNTS = [(50, 10), (10, 5)]


def discount(units):
    """Return the percent that the supplier takes off an order."""
    for minimum, percent in DISCOUNTS:
        if units >= minimum:
            return percent
    return 0


def test_nine_units_have_no_discount():
    assert discount(9) == 0


def test_ten_units_have_5_percent():
    assert discount(10) == 5


def test_fifty_units_have_10_percent():
    assert discount(50) == 10
