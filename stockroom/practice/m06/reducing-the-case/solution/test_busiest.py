# practice/m06/reducing-the-case/solution/test_busiest.py
def busiest(lines):
    """Return the SKU with the most units removed."""
    return max(lines, key=lambda line: line.split()[1]).split()[0]


# This test still fails: the case is reduced, and the defect is not fixed.
LINES = [
    "KEY-002 10",
    "MOU-001 9",
]


def test_the_busiest_product_has_the_most_units():
    units = {sku: int(number) for sku, number in map(str.split, LINES)}
    most = max(units.values())
    assert units[busiest(LINES)] == most
