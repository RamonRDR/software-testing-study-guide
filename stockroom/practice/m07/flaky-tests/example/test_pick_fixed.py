# practice/m07/flaky-tests/example/test_pick_fixed.py
import random

import pytest

SKUS = ["CAB-001", "HUB-001", "KEY-001", "MOU-001", "PEN-001"]


def pick_to_count(skus, rng=random):
    """Choose two different products to count today."""
    return rng.sample(skus, 2)


@pytest.mark.parametrize("seed", range(8))
def test_the_two_products_are_different(seed):
    first, second = pick_to_count(SKUS, random.Random(seed))
    assert first != second
