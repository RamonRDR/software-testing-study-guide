# practice/m06/reducing-the-case/example/test_reduced.py
from itertools import groupby

from stockroom.rules import Product


def units_by_family(products):
    """Add the units of the products whose SKU starts with the same letters."""
    families = groupby(products, key=lambda product: product.sku[:3])
    return {family: sum(p.quantity for p in group) for family, group in families}


def test_a_family_split_by_another_keeps_all_its_units():
    products = [
        Product("CAB-001", "USB cable", quantity=1, reorder_point=0),
        Product("MOU-001", "Mouse", quantity=1, reorder_point=0),
        Product("CAB-002", "Network cable", quantity=1, reorder_point=0),
    ]
    assert units_by_family(products) == {"CAB": 2, "MOU": 1}
