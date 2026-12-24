# practice/m02/negative-cases/example/test_receive_refuses.py
import pytest

from stockroom.rules import Product, receive

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "error", "message"), [
    pytest.param(0, ValueError, "amount must be at least 1", id="zero"),
    pytest.param(-5, ValueError, "amount must be at least 1", id="negative"),
    pytest.param("5", TypeError, "amount must be a whole number", id="text"),
    pytest.param(None, TypeError, "amount must be a whole number", id="missing"),
    pytest.param(True, TypeError, "amount must be a whole number", id="yes or no"),
])
def test_invalid_amount_is_refused(amount, error, message):
    with pytest.raises(error, match=message):
        receive(CABLE, amount)


def test_the_same_product_accepts_a_valid_amount():
    assert receive(CABLE, 5).quantity == 15
