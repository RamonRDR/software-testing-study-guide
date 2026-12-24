# practice/m09/flaky-suite-rescue/solution/test_references.py
import random
from datetime import date

from stockroom.references import new_reference


def fifth_of_january():
    return date(2027, 1, 5)


class SmallNumber:
    """Chance under control: the choice is always the same small number."""

    def randrange(self, stop):
        return 42


def test_the_same_seed_gives_the_same_reference():
    first = new_reference(fifth_of_january, random.Random(7))
    assert new_reference(fifth_of_january, random.Random(7)) == first


def test_a_reference_has_the_date_and_four_digits():
    assert new_reference(fifth_of_january, SmallNumber()) == "ORD-20270105-0042"
