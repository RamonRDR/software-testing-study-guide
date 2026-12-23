# practice/m01/reading-reports/example/test_broken.py
from stockroom.rules import Product, receive

CABLE = Prodct("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_units():
    assert receive(CABLE, 5).quantity == 15
