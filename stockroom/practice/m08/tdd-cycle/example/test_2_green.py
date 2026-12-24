# practice/m08/tdd-cycle/example/test_2_green.py
def discount(units):
    return 0


def test_nine_units_have_no_discount():
    assert discount(9) == 0
