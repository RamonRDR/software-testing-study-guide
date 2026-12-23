# practice/m03/setup-and-cleanup/solution/test_scanner.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


class Scanner:
    """The only barcode scanner of the stockroom: one user at a time."""

    in_use = False

    def open(self):
        if Scanner.in_use:
            raise RuntimeError("the scanner is in use")
        Scanner.in_use = True

    def close(self):
        Scanner.in_use = False

    def read(self, label):
        return label.strip().upper()


@pytest.fixture
def scanner():
    device = Scanner()
    device.open()
    yield device
    device.close()


@pytest.fixture
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_a_scanned_product(scanner, stock):
    stock.receive(scanner.read("cab-001"), 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_a_scanned_product(scanner, stock):
    stock.remove(scanner.read("cab-001"), 3)
    assert stock.get("CAB-001").quantity == 7
