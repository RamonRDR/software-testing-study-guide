# practice/m10/built-in-markers/test_markers.py
import sys

import pytest

from stockroom.mail import send_mail
from stockroom.rules import Product, needs_restock, receive, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.skip(reason="the supplier list does not exist yet")
def test_supplier_of_a_product():
    assert CABLE.supplier == "Example Cables"


@pytest.mark.skipif(sys.version_info < (3, 12), reason="needs Python 3.12")
def test_receive_adds_units():
    assert receive(CABLE, 5).quantity == 15


@pytest.mark.xfail(reason="lower case is not accepted yet")
def test_sku_in_lower_case():
    assert Product("cab-001", "USB cable", 10, 4).sku == "CAB-001"


@pytest.mark.xfail(raises=AssertionError, reason="spaces are not removed yet")
def test_name_loses_the_spaces_around_it():
    assert Product("CAB-001", " USB cable ", 10, 4).name == "USB cable"


@pytest.mark.xfail(strict=True, reason="labels are not checked yet")
def test_name_has_a_limit():
    with pytest.raises(ValueError):
        Product("CAB-001", "x" * 1_000, 10, 4)


@pytest.mark.parametrize("quantity", [0, 3, 4])
def test_low_product_needs_restock(quantity):
    assert needs_restock(Product("CAB-001", "USB cable", quantity, 4)) is True


@pytest.fixture
def no_mail_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)


@pytest.mark.usefixtures("no_mail_server")
def test_mail_needs_a_server():
    with pytest.raises(RuntimeError, match="set STOCKROOM_MAIL_HOST"):
        send_mail("ana@example.com", "subject", "text")


@pytest.mark.slow
def test_many_small_removals():
    cable = receive(CABLE, 10_000)
    for _ in range(10_000):
        cable = remove(cable, 1)
    assert cable == CABLE
