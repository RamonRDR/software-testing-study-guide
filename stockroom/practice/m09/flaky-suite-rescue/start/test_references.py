# practice/m09/flaky-suite-rescue/start/test_references.py
import random
from datetime import date

from stockroom.references import new_reference


def test_the_same_seed_gives_the_same_reference():
    random.seed(7)
    first = new_reference()
    random.seed(7)
    assert new_reference() == first


def test_two_references_are_different():
    assert new_reference() != new_reference()


def test_a_reference_has_the_date_and_a_number():
    assert new_reference() == f"ORD-{date.today():%Y%m%d}-0791"
