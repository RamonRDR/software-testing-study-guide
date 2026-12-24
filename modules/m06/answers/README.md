# M06 Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Answers to the guided activities of M06. Try each activity first. When a question is open, the text says what a good answer needs.

## Reading a Traceback

```text
$ python -m pytest -q --tb=short practice/m06/reading-tracebacks/start
F                                                                        [100%]
=================================== FAILURES ===================================
__________________________ test_one_line_for_each_sku __________________________
practice/m06/reading-tracebacks/start/test_stock_lines.py:23: in stock_lines
    lines.append(f"{sku}: {stock.get(sku).quantity} units")
                           ^^^^^^^^^^^^^^
stockroom/stock.py:24: in get
    raise UnknownProduct(f"{sku} is not in the stock")
E   stockroom.stock.UnknownProduct:  MOU-001 is not in the stock

During handling of the above exception, another exception occurred:
practice/m06/reading-tracebacks/start/test_stock_lines.py:31: in test_one_line_for_each_sku
    assert stock_lines(make_stock(), skus) == ["CAB-001: 10 units", "MOU-001: 3 units"]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
practice/m06/reading-tracebacks/start/test_stock_lines.py:25: in stock_lines
    lines.append("not found: " + error)
                 ^^^^^^^^^^^^^^^^^^^^^
E   TypeError: can only concatenate str (not "UnknownProduct") to str
=========================== short test summary info ============================
FAILED practice/m06/reading-tracebacks/start/test_stock_lines.py::test_one_line_for_each_sku
1 failed in 0.03s
```

1. `UnknownProduct`, raised in `stockroom/stock.py`. The message has two spaces before `MOU-001`: the SKU itself begins with a space.
2. "During handling" means that the code that was handling the unknown product failed too. The `TypeError` does not explain the first problem. It is another one.
3. `read_skus` leaves the space after the comma in the SKU. `stock_lines` joins a text and an exception, which Python does not allow.

```python
# from practice/m06/reading-tracebacks/solution/test_stock_lines.py
def read_skus(text):
    """Return the SKUs of a list separated by commas."""
    return [sku.strip() for sku in text.split(",")]


def stock_lines(stock, skus):
    """Return one line for each SKU, also for the unknown ones."""
    lines = []
    for sku in skus:
        try:
            lines.append(f"{sku}: {stock.get(sku).quantity} units")
        except UnknownProduct as error:
            lines.append(f"not found: {error}")
    return lines
```

```python
# from practice/m06/reading-tracebacks/solution/test_stock_lines.py
def test_an_unknown_sku_has_a_line_too():
    assert stock_lines(make_stock(), ["KEY-001"]) == ["not found: KEY-001 is not in the stock"]
```

```text
$ python -m pytest -q practice/m06/reading-tracebacks/solution
..                                                                       [100%]
2 passed in 0.02s
```

Without the new test, the defect in `stock_lines` would stay hidden. When `read_skus` is corrected, the original test finds both products and never reaches the `except`. Correcting only `stock_lines` is not enough either: the test would then receive a "not found" line for a mouse that exists.

## Debugging with pdb

These are the values at the three stops:

```text
('CAB-001', ['CAB-001', 'HUB-001', 'KEY-001', 'MOU-001'])
('KEY-001', ['HUB-001', 'KEY-001', 'MOU-001'])
('MOU-001', ['HUB-001', 'KEY-001', 'MOU-001'])
```

The loop never visits `HUB-001`. After `CAB-001` is removed, all the others move one place to the left. The hub goes to the first position, which the loop has already read, and the loop continues with the second, where the keyboard now is. The function changes the same list that it is reading.

Creating a new list avoids the problem, and the list of the caller stays as it was:

```python
# from practice/m06/debugging-with-pdb/solution/test_only_low.py
def only_low(stock, skus):
    """Return the SKUs that need restock, in the same order."""
    low = stock.to_restock()
    return [sku for sku in skus if sku in low]
```

```text
$ python practice/check.py m06/debugging-with-pdb --solution
Tests that pass on the correct code: 1
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  restock-always: every product needs restock
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Looping over a copy, with `for sku in list(skus):`, also passes. A good answer explains the skipped product by the change in the list, and not by a wrong reorder point.

## Logs and Captured Output

```python
# from practice/m06/logs-and-captured-output/solution/test_failed_alert.py
def test_a_failed_alert_is_logged_as_an_error(caplog):
    notify(make_stock(), broken_send, FakeHistory(), FRIDAY)
    [record] = caplog.records
    assert record.levelno == logging.ERROR
    assert "MOU-001" in record.getMessage()
    assert "server is down" in record.getMessage()
```

At the top, the file now also imports `logging`.

```text
$ python practice/check.py m06/logs-and-captured-output --solution
Tests that pass on the correct code: 2
caught  alert-hides-failure: a failed alert leaves no record in the log
caught  m06-failure-logged-as-warning: a failed alert is logged as a warning, not as an error
caught  m06-failure-without-reason: the log of a failed alert does not say why it failed
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

The level matters because a person may look only for errors. The product and the reason tell them what to do. The test does not need `caplog.set_level`: `ERROR` is above `WARNING`, so Python does not ignore it. A good answer checks the level, the SKU and the reason, and does not copy the whole message.

## Reproducing a Defect

The file starts with three bytes that you do not see in an editor: `\xef\xbb\xbf`. They are the UTF-8 mark, which some programs write at the beginning of a file. The previous version read them as part of the first column, so its name was not `sku`. When the colleague copied the text into a new file, the mark stayed behind.

In Python, the encoding `utf-8-sig` writes the mark:

```python
# from practice/m06/reproducing-a-defect/solution/test_supplier_file.py
def test_a_file_that_starts_with_the_utf_8_mark_is_imported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(TEXT, encoding="utf-8-sig")
    assert [product.sku for product in read_products(path).products] == ["CAB-001"]
```

```text
$ python practice/check.py m06/reproducing-a-defect --solution
Tests that pass on the correct code: 1
caught  m06-supplier-file-refused: the file of the supplier is refused, as in the report
Planted defects caught: 1 of 1
This does not prove that the suite is complete.
```

With the defect, the message is the one in the report:

```text
$ python practice/check.py m06/reproducing-a-defect --solution --show m06-supplier-file-refused
F                                                                        [100%]
=================================== FAILURES ===================================
___________ test_a_file_that_starts_with_the_utf_8_mark_is_imported ____________
suite/test_supplier_file.py:10: in test_a_file_that_starts_with_the_utf_8_mark_is_imported
    assert [product.sku for product in read_products(path).products] == ["CAB-001"]
                                       ^^^^^^^^^^^^^^^^^^^
stockroom/importer.py:22: in read_products
    raise ValueError(f"{path.name} must have the columns {', '.join(COLUMNS)}")
E   ValueError: products.csv must have the columns sku, name, quantity, reorder_point
=========================== short test summary info ============================
FAILED suite/test_supplier_file.py::test_a_file_that_starts_with_the_utf_8_mark_is_imported
1 failed in 0.03s
```

Writing the bytes with `path.write_bytes` is also a good answer. The `\r\n` at the end of the line is another difference between the two files, but a file with only that difference is accepted. What matters is that the test has the mark, and that you compared the message with the report.

## Reducing the Failing Case

One of the possible cases:

```python
# from practice/m06/reducing-the-case/solution/test_busiest.py
# This test still fails: the case is reduced, and the defect is not fixed.
LINES = [
    "KEY-002 10",
    "MOU-001 9",
]
```

```text
$ python -m pytest -q --tb=short practice/m06/reducing-the-case/solution
F                                                                        [100%]
=================================== FAILURES ===================================
_________________ test_the_busiest_product_has_the_most_units __________________
practice/m06/reducing-the-case/solution/test_busiest.py:17: in test_the_busiest_product_has_the_most_units
    assert units[busiest(LINES)] == most
E   assert 9 == 10
=========================== short test summary info ============================
FAILED practice/m06/reducing-the-case/solution/test_busiest.py::test_the_busiest_product_has_the_most_units
1 failed in 0.02s
```

The two numbers need a different number of digits, and the smaller one must come later in the order of a dictionary, as 9 does with 10. The function compares texts and not numbers:

```pycon
>>> "9" > "10"
True
>>> 9 > 10
False
```

The original case had the same cause, with 95 and 120.

The correction is `int(line.split()[1])` in the `key`. A good answer has two lines, still fails, and explains the cause by the shape of the numbers. The products do not matter.

## Regression Tests

```python
# from practice/m06/regression-tests/solution/test_alert_reports.py
def test_a_product_still_low_has_an_alert_on_the_next_day(history):
    notify(make_stock(), working_send, history, FRIDAY)
    assert notify(make_stock(), working_send, history, SATURDAY) == ["KEY-001"]


def test_a_failed_alert_is_sent_when_the_server_comes_back(history):
    notify(make_stock(), broken_send, history, FRIDAY)
    assert notify(make_stock(), working_send, history, FRIDAY) == ["KEY-001"]
```

`SATURDAY` is `date(2027, 1, 16)`, written next to `FRIDAY`.

```text
$ python practice/check.py m06/regression-tests --solution
Tests that pass on the correct code: 2
caught  history-ignores-day: an alert counts for every day
caught  alert-recorded-before-sending: an alert that failed is recorded as sent
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

In both reports, the defect appears in the second call. The first call only prepares the situation, so its result does not need an `assert` here. The first report needs another day with the same history. The second needs the same day, with a server that works again.

A good answer has both calls in each test and a name that states the rule. It is also good to check that no other alert is sent on the same day, but that is another rule.

## Finding the Commit with git bisect

```python
# practice/m06/bisecting-history/solution/test_cost.py
from delivery import delivery_cost


def test_ten_units_have_free_delivery():
    assert delivery_cost(10) == 0
```

```bash
git bisect start HEAD HEAD~8
git bisect run python -m pytest -q test_cost.py
git show refs/bisect/bad
git bisect reset
```

```text
Bisecting: 3 revisions left to test after this (roughly 2 steps)
[2d2deaec4203f32eafcb6355867eb89b5e2ca2a6] Mention the weekend
1 passed in 0.01s
Bisecting: 1 revision left to test after this (roughly 1 step)
[8e21fb5848ccbbefa7fca7a4ff1c31d568c22775] Shorten the cost rule
1 failed in 0.02s
Bisecting: 0 revisions left to test after this (roughly 0 steps)
[c458e10f5eaa7f7e7057d6950dabd71379ba46fa] Name the cost
1 passed in 0.00s
8e21fb5848ccbbefa7fca7a4ff1c31d568c22775 is the first bad commit
    Shorten the cost rule
```

```diff
-    if units >= 10:
-        return 0
-    cost = 5
-    return cost
+    return 0 if units > 10 else 5
```

The commit is "Shorten the cost rule". It made the code shorter and changed `>=` to `>`, so 10 units no longer have free delivery.

The good commit is `HEAD~8`, "Add the delivery cost", or any other between it and the commit that broke the rule. In the older ones, `delivery_cost` does not exist. There, pytest cannot import the function, ends with 2, and Git would call that commit bad for the wrong reason.

The script and the first search have their own tests, which run in a temporary folder:

```text
$ python -m pytest -q practice/m06/bisecting-history/example
..                                                                       [100%]
2 passed in 1.44s
```

[Back to the guide](../../../README.md)
