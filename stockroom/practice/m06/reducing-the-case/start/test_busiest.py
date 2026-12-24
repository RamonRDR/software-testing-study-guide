# practice/m06/reducing-the-case/start/test_busiest.py
def busiest(lines):
    """Return the SKU with the most units removed."""
    return max(lines, key=lambda line: line.split()[1]).split()[0]


LINES = [
    "CAB-001 120",
    "CAB-002 35",
    "CAM-001 4",
    "HUB-001 18",
    "KEY-001 27",
    "KEY-002 40",
    "MOU-001 6",
    "MOU-002 95",
]


def test_the_busiest_product_has_the_most_units():
    units = {sku: int(number) for sku, number in map(str.split, LINES)}
    most = max(units.values())
    assert units[busiest(LINES)] == most
