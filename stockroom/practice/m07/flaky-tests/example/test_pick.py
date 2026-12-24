# practice/m07/flaky-tests/example/test_pick.py
import random

SKUS = ["CAB-001", "HUB-001", "KEY-001", "MOU-001", "PEN-001"]


def pick_to_count(skus, rng=random):
    """Choose two different products to count today."""
    return [rng.choice(skus), rng.choice(skus)]


def test_the_two_products_are_different():
    first, second = pick_to_count(SKUS)
    assert first != second
