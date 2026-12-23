# practice/m02/from-rule-to-cases/solution/test_to_restock.py
from stockroom.rules import Product
from stockroom.stock import Stock

LOW_MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
LOW_KEYBOARD = Product("KEY-001", "Keyboard", quantity=1, reorder_point=2)
FULL_CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_only_products_that_need_restock_are_listed():
    assert Stock([LOW_MOUSE, FULL_CABLE]).to_restock() == ["MOU-001"]


def test_the_list_is_in_sku_order():
    assert Stock([LOW_MOUSE, LOW_KEYBOARD]).to_restock() == ["KEY-001", "MOU-001"]


def test_the_list_is_empty_when_nothing_needs_restock():
    assert Stock([FULL_CABLE]).to_restock() == []
