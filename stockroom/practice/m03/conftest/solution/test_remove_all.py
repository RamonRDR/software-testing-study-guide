# practice/m03/conftest/solution/test_remove_all.py
import pytest

from stockroom.rules import InsufficientStock


def test_refused_remove_all_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10
