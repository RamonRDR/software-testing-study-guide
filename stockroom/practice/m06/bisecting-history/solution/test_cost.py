# practice/m06/bisecting-history/solution/test_cost.py
from delivery import delivery_cost


def test_ten_units_have_free_delivery():
    assert delivery_cost(10) == 0
