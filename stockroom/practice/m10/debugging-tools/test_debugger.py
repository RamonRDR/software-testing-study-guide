# practice/m10/debugging-tools/test_debugger.py
import bdb
import io
import pdb
from contextlib import suppress

from stockroom.rules import Product, needs_restock

PRODUCTS = [
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
]


def units_to_order(products):
    total = 0
    for product in products:
        if needs_restock(product):
            total += product.reorder_point * 2 - product.quantity
    return total


def debug(*commands):
    """Stop at the first line of units_to_order, type the commands, return the answers."""
    screen = io.StringIO()
    debugger = pdb.Pdb(stdin=io.StringIO("\n".join([*commands, "q"]) + "\n"),
                       stdout=screen, nosigint=True, readrc=False)
    with suppress(bdb.BdbQuit):
        debugger.runcall(units_to_order, PRODUCTS)
    debugger.clear_all_breaks()
    # The first answer is the line of the stop, and the last one belongs to q.
    return [answer.strip() for answer in screen.getvalue().split("(Pdb) ")[1:-1]]


# python -m pytest -q --pdb practice/m06/debugging-with-pdb/example/test_orders.py
def test_units_to_order():
    assert units_to_order(PRODUCTS) == 10


def test_p_prints_a_value():
    assert debug("p products[0].sku, len(products)") == ["('KEY-001', 2)"]


def test_n_runs_the_line():
    # The first line is "total = 0".
    *_, total = debug("n", "p total")
    assert total == "0"


def test_s_goes_inside_the_function():
    *_, step = debug("n", "n", "s")
    assert "rules.py" in step
    assert "needs_restock(product)" in step


def test_c_continues_until_the_next_stop():
    *_, sku = debug("b needs_restock", "c", "c", "p product.sku")
    assert sku == "'MOU-001'"


# git bisect start HEAD HEAD~11
# git bisect run python -m pytest -q test_thursday.py
# git bisect reset
