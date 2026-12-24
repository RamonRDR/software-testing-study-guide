import random
import re
from datetime import date

from stockroom.references import new_reference


class FixedChoice:
    def randrange(self, stop):
        assert stop == 10_000
        return 427


def test_reference_has_the_date_and_four_digits():
    assert new_reference(lambda: date(2027, 1, 5), FixedChoice()) == "ORD-20270105-0427"


def test_a_seed_gives_the_same_references():
    first, second = random.Random(7), random.Random(7)
    assert new_reference(rng=first)[-4:] == new_reference(rng=second)[-4:]


def test_default_format():
    assert re.fullmatch(r"ORD-\d{8}-\d{4}", new_reference())
