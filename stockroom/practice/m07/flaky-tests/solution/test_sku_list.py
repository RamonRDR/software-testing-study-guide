# practice/m07/flaky-tests/solution/test_sku_list.py
def sku_list(skus):
    """Return each SKU once, for the text of a message."""
    return ", ".join(sorted(set(skus)))


def test_a_repeated_sku_appears_once():
    skus = ["MOU-001", "CAB-001", "MOU-001"]
    assert sku_list(skus) == "CAB-001, MOU-001"
