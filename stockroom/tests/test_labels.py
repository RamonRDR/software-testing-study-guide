"""The labels as they are today, with their odd cases. See the module."""
import pytest

from stockroom.labels import label
from stockroom.rules import Product


def product(name="USB cable", quantity=10):
    return Product("CAB-001", name, quantity=quantity, reorder_point=4)


@pytest.mark.parametrize(("quantity", "text"), [
    (5, "001 USB CABLE"),
    (4, "001 * USB CABLE"),
    (1, "001 * USB CABLE"),
    (0, "001 OUT USB CABLE"),
])
def test_shelf_label(quantity, text):
    assert label(product(quantity=quantity)) == text


@pytest.mark.parametrize("quantity", [10, 4, 0])
def test_box_label_shows_only_the_units(quantity):
    assert label(product(quantity=quantity), f=1) == f"001 USB CABLE x{quantity}"


def test_long_name_is_cut():
    assert label(product("Mechanical keyboards"), w=20) == "001 MECHANICAL KEYBOARDS"
    assert label(product("Mechanical keyboards"), w=19) == "001 MECHANICAL KEYBOAR."


def test_mark_is_not_part_of_the_width():
    assert label(product(quantity=1), w=9) == "001 * USB CABLE"


def test_spaces_around_the_name_are_ignored():
    assert label(product("  USB cable ")) == "001 USB CABLE"
