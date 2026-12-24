# practice/m08/legacy-code/solution/test_label_today.py
from stockroom.labels import label
from stockroom.rules import Product


def product(name="USB cable", quantity=10):
    return Product("CAB-001", name, quantity=quantity, reorder_point=4)


def test_shelf_label():
    assert label(product()) == "001 USB CABLE"


def test_a_name_with_exactly_the_width_is_not_cut():
    assert label(product("USB cable"), w=9) == "001 USB CABLE"


def test_box_label_shows_the_units():
    assert label(product(quantity=10), f=1) == "001 USB CABLE x10"


def test_box_label_of_a_low_product_has_no_mark():
    assert label(product(quantity=3), f=1) == "001 USB CABLE x3"


def test_spaces_around_the_name_are_removed():
    assert label(product("  USB cable ")) == "001 USB CABLE"
