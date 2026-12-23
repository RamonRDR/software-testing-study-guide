# practice/m01/markers-skip-xfail/example/test_marked.py
import pytest

from stockroom.rules import Product, receive


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.slow
def test_many_small_deliveries():
    cable = make_cable()
    for _ in range(10_000):
        cable = receive(cable, 1)
    assert cable.quantity == 10_010


@pytest.mark.skip(reason="the supplier list does not exist yet")
def test_supplier_of_a_product():
    assert make_cable().supplier == "Example Cables"


@pytest.mark.xfail(raises=AssertionError, reason="spaces around a name are not removed yet")
def test_name_loses_the_spaces_around_it():
    cable = Product("CAB-001", " USB cable ", quantity=10, reorder_point=4)
    assert cable.name == "USB cable"
