# practice/m09/validation-negative-cases/extension/test_other_digits.py
import pytest

from stockroom.rules import Product


def test_digits_of_another_alphabet_are_refused():
    sku = "CAB-\u0661\u0662\u0663"
    assert sku[4:].isdigit()
    with pytest.raises(ValueError, match="sku must look like ABC-123"):
        Product(sku, "USB cable", quantity=10, reorder_point=4)
