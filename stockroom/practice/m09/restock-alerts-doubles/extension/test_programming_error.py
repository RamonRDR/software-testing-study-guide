# practice/m09/restock-alerts-doubles/extension/test_programming_error.py
from datetime import date

import pytest

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock


class NothingSent:
    def was_sent(self, sku, day):
        return False


def test_an_error_that_is_not_of_the_mail_is_not_hidden():
    def wrong_send(subject):
        """This function forgot the text, so the call raises TypeError."""

    stock = Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])
    with pytest.raises(TypeError):
        notify(stock, wrong_send, NothingSent(), date(2027, 1, 15))
