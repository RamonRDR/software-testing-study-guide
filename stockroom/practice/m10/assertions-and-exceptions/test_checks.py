# practice/m10/assertions-and-exceptions/test_checks.py
import re

import pytest

from stockroom.forecast import days_left
from stockroom.rules import InsufficientStock, Product, needs_restock, receive, remove
from stockroom.stock import Stock
from stockroom.storage import load

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def test_receive_adds_units():
    assert receive(CABLE, 5).quantity == 15


def test_a_product_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True


def test_a_delivery_changes_one_quantity():
    stock = Stock([MOUSE, CABLE])
    stock.receive("CAB-001", 5)
    quantities = {product.sku: product.quantity for product in stock.products()}
    assert quantities == {"MOU-001": 3, "CAB-001": 15}


def test_days_left_for_a_fraction():
    assert days_left(CABLE, 0.1) == pytest.approx(100)


def test_days_left_with_two_decimal_places():
    assert days_left(CABLE, 3) == pytest.approx(3.33, abs=0.01)


def test_remove_refuses_more_than_the_stock():
    with pytest.raises(InsufficientStock):
        remove(CABLE, 11)


def test_remove_says_which_value_is_wrong():
    with pytest.raises(ValueError, match="amount must be at least 1$"):
        remove(CABLE, 0)


def test_load_names_the_broken_file(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("not a list", encoding="utf-8")
    with pytest.raises(ValueError, match=re.escape("stock.json is not a valid")):
        load(path)


def test_the_original_error_is_kept(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("{}", encoding="utf-8")
    with pytest.raises(ValueError) as caught:
        load(path)
    assert str(caught.value.__cause__) == "the file must contain a list of products"
