# practice/m10/command-line-options/test_moves.py
import pytest

from stockroom.rules import Product, needs_restock, receive, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


# python -m pytest -q practice/m10/command-line-options/test_moves.py::test_receive_adds_units
def test_receive_adds_units():
    assert receive(CABLE, 5).quantity == 15


# python -m pytest -q --tb=line practice/m10/command-line-options
def test_remove_takes_units():
    # Wrong on purpose: 3 units leave 7, and this page uses the failure.
    assert remove(CABLE, 3).quantity == 8


@pytest.mark.skip(reason="no supplier list yet")
def test_supplier_of_a_product():
    assert CABLE.supplier == "Example Cables"


# python -m pytest -q -m "not slow" practice/m10/command-line-options
@pytest.mark.slow
def test_many_small_deliveries():
    cable = CABLE
    for _ in range(10_000):
        cable = receive(cable, 1)
    assert cable.quantity == 10_010


# python -m pytest -q -k "restock and not low" practice/m10/command-line-options
def test_full_product_needs_no_restock():
    assert needs_restock(CABLE) is False


def test_low_product_needs_restock():
    assert needs_restock(remove(CABLE, 6)) is True


# python -m pytest -q --durations=3 --durations-min=0.01 practice/m10/command-line-options
# python -m pytest -q --tb=no practice/m10/command-line-options
