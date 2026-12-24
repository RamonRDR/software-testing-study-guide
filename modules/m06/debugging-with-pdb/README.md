# Debugging with pdb

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Stop at a failure, inspect values and step through the code with pdb

## Prerequisites

[Reading a Traceback](../reading-tracebacks/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A failure shows the final values. To see how the code arrived there, you can stop it and look. `pdb` is the debugger that comes with Python: it stops the program at one line, shows `(Pdb)` and waits for a command.

There are two ways to stop:

- `python -m pytest --pdb` stops at each failure, so you can look at the values that were there.
- `breakpoint()`, written in the code, stops just before the next line runs, so you can follow the code from there.

Five commands are enough to begin:

- `p expression` prints a value.
- `n` runs the current line and stops at the next one.
- `s` does the same, but when the line calls a function, it goes inside it.
- `c` continues until the next stop.
- `q` quits.

Before you look at a value, say what you expect to see. The defect is near the first value that surprises you.

## Examples

Each low product should be ordered up to twice its reorder point. The mouse has 3 units and a reorder point of 5, so the order should be 7:

```python
# practice/m06/debugging-with-pdb/example/test_orders.py
from stockroom.rules import Product, needs_restock

PRODUCTS = [
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
]


def units_to_order(products):
    """For each low product, order up to twice its reorder point."""
    orders = {}
    units = 0
    for product in products:
        if needs_restock(product):
            units += product.reorder_point * 2 - product.quantity
            orders[product.sku] = units
    return orders


def test_each_product_has_its_own_units():
    orders = units_to_order(PRODUCTS)
    assert orders == {"KEY-001": 3, "MOU-001": 7}
```

`test_orders_stopped.py` is the same file with one more line:

```python
# from practice/m06/debugging-with-pdb/example/test_orders_stopped.py
    for product in products:
        if needs_restock(product):
            breakpoint()
            units += product.reorder_point * 2 - product.quantity
            orders[product.sku] = units
```

Run the two commands and type what appears after `(Pdb)` in the next section:

```bash
python -m pytest -q --pdb practice/m06/debugging-with-pdb/example/test_orders.py
python -m pytest -q practice/m06/debugging-with-pdb/example/test_orders_stopped.py
```

## Expected results

Without the debugger, the failure shows that the mouse has 10 and not 7:

```text
$ python -m pytest -q practice/m06/debugging-with-pdb/example/test_orders.py
F                                                                        [100%]
=================================== FAILURES ===================================
_____________________ test_each_product_has_its_own_units ______________________

    def test_each_product_has_its_own_units():
        orders = units_to_order(PRODUCTS)
>       assert orders == {"KEY-001": 3, "MOU-001": 7}
E       AssertionError: assert {'KEY-001': 3, 'MOU-001': 10} == {'KEY-001': 3, 'MOU-001': 7}
E         
E         Omitting 1 identical items, use -vv to show
E         Differing items:
E         {'MOU-001': 10} != {'MOU-001': 7}
E         Use -v to get more diff

practice/m06/debugging-with-pdb/example/test_orders.py:23: AssertionError
=========================== short test summary info ============================
FAILED practice/m06/debugging-with-pdb/example/test_orders.py::test_each_product_has_its_own_units
1 failed in 0.02s
```

With `--pdb`, pytest shows the same failure and stops at the `assert`. Your terminal also shows some separator lines and the complete path of the file. Here the lines are left out and the path is shortened:

```text
> practice/m06/debugging-with-pdb/example/test_orders.py(23)test_each_product_has_its_own_units()
-> assert orders == {"KEY-001": 3, "MOU-001": 7}
(Pdb) p orders
{'KEY-001': 3, 'MOU-001': 10}
(Pdb) q
```

The wrong value is there, but `units_to_order` has already returned. The stop is too late to see how it was made. The second command stops inside the loop:

```text
> practice/m06/debugging-with-pdb/example/test_orders_stopped.py(17)units_to_order()
-> units += product.reorder_point * 2 - product.quantity
(Pdb) p product.sku, units
('KEY-001', 0)
(Pdb) n
> practice/m06/debugging-with-pdb/example/test_orders_stopped.py(18)units_to_order()
-> orders[product.sku] = units
(Pdb) p units
3
(Pdb) c
> practice/m06/debugging-with-pdb/example/test_orders_stopped.py(17)units_to_order()
-> units += product.reorder_point * 2 - product.quantity
(Pdb) p product.sku, units
('MOU-001', 3)
(Pdb) q
```

The line with the arrow has not run yet. For the keyboard, `units` starts at 0 and becomes 3, as expected. For the mouse, it should start at 0 again, but it is already 3. The units of the first product are added to the second, and 3 plus 7 gives the 10 of the failure. The correction is `units =` in place of `units +=`.

## Common errors

Pressing `n` many times with no question in mind: stop close to the suspicious value and look at two or three names. Thinking that the line with the arrow has already run. Leaving `breakpoint()` in the code: where there is no keyboard to answer, as on a server, the test fails with `BdbQuit`.

## Safety

What you type at `(Pdb)` runs as real code, so a call that deletes or sends something really does it. Do not stop a program that is serving real people.

## Guided activity

`only_low` should keep only the products that need restock, but the USB hub, with 9 units and a reorder point of 3, stays in the list:

```python
# from practice/m06/debugging-with-pdb/start/test_only_low.py
def only_low(stock, skus):
    """Return the SKUs that need restock, in the same order."""
    low = stock.to_restock()
    for sku in skus:
        if sku not in low:
            skus.remove(sku)
    return skus


def test_only_the_low_products_stay():
    skus = ["CAB-001", "HUB-001", "KEY-001", "MOU-001"]
    assert only_low(make_stock(), skus) == ["KEY-001", "MOU-001"]
```

```bash
python -m pytest -q practice/m06/debugging-with-pdb/start
```

Write `breakpoint()` as the first line inside the `for`, run the test again and, at each stop, use `p sku, skus` and then `c`. Write down which SKUs the loop visits. Which one is never visited, and why?

Correct the function, remove `breakpoint()` and run the checker:

```bash
python practice/check.py m06/debugging-with-pdb
```

Compare with the [answer](../answers/README.md#debugging-with-pdb).

## Summary

`--pdb` shows the values at the failure. `breakpoint()` shows how they were made. Say what you expect, look, and stop at the first surprise.

## Navigation

[Guide](../../../README.md) · [Previous: Reading a Traceback](../reading-tracebacks/README.md) · [Next: Logs and Captured Output](../logs-and-captured-output/README.md)
