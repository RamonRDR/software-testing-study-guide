# practice/m09/validation-negative-cases/extension/test_two_problems.py
import pytest

from stockroom.rules import Product


def test_a_product_with_two_problems_is_refused():
    with pytest.raises(ValueError):
        Product("cab-001", "USB cable", quantity=-1, reorder_point=4)
