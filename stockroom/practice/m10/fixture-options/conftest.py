# practice/m10/fixture-options/conftest.py
import pytest

from stockroom.rules import Product


@pytest.fixture
def cable():
    """Any test in this folder can ask for this cable."""
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
