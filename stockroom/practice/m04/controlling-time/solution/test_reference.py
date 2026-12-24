# practice/m04/controlling-time/solution/test_reference.py
from datetime import date

from stockroom.references import new_reference


class FixedChoice:
    def __init__(self, number):
        self.number = number

    def randrange(self, stop):
        return self.number


def test_reference_has_the_date_and_four_digits():
    reference = new_reference(lambda: date(2026, 1, 5), FixedChoice(42))
    assert reference == "ORD-20260105-0042"
