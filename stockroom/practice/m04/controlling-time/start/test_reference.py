# practice/m04/controlling-time/start/test_reference.py
import re

from stockroom.references import new_reference


def test_reference_has_a_date_and_four_digits():
    assert re.fullmatch(r"ORD-\d{8}-\d{4}", new_reference())
