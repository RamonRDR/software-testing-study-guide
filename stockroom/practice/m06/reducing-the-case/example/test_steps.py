# practice/m06/reducing-the-case/example/test_steps.py
from itertools import groupby

import pytest

from stockroom.rules import Product


def units_by_family(products):
    """Add the units of the products whose SKU starts with the same letters."""
    families = groupby(products, key=lambda product: product.sku[:3])
    return {family: sum(p.quantity for p in group) for family, group in families}


A = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
B = Product("HUB-001", "USB hub", quantity=9, reorder_point=3)
C = Product("KEY-001", "Keyboard", quantity=1, reorder_point=2)
D = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
E = Product("CAB-002", "Network cable", quantity=25, reorder_point=10)
F = Product("CAM-001", "Camera", quantity=4, reorder_point=2)


@pytest.mark.parametrize("products", [
    pytest.param([A, B, C, D, E, F], id="all six"),
    pytest.param([A, B, C], id="first half"),
    pytest.param([D, E, F], id="second half"),
    pytest.param([A, C, D, E, F], id="without B"),
    pytest.param([A, D, E, F], id="without B, C"),
    pytest.param([A, E, F], id="without B, C, D"),
    pytest.param([A, D, E], id="without B, C, F"),
])
def test_no_unit_is_lost(products):
    totals = units_by_family(products)
    assert sum(totals.values()) == sum(p.quantity for p in products)
