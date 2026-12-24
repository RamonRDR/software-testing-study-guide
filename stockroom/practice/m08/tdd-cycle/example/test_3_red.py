# practice/m08/tdd-cycle/example/test_3_red.py
def discount(units):
    return 0


def test_nine_units_have_no_discount():
    assert discount(9) == 0


def test_ten_units_have_5_percent():
    assert discount(10) == 5
