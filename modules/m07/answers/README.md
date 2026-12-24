# M07 Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Answers to the guided activities of M07. Try each activity first. When a question is open, the text says what a good answer needs.

## Line and Branch Coverage

```text
$ python -m pytest -q --cov=stockroom.importer --cov-branch --cov-report= practice/m07/line-and-branch-coverage/start
..                                                                       [100%]
2 passed in 0.06s
```

```text
$ python -m coverage report --show-missing
Name                    Stmts   Miss Branch BrPart  Cover   Missing
-------------------------------------------------------------------
stockroom/importer.py      33      3      8      3    85%   22, 27, 39
-------------------------------------------------------------------
TOTAL                      33      3      8      3    85%
```

- Line 22 refuses a file with other columns. A header with only `sku,name` reaches it.
- Line 27 reports a repeated SKU. It needs two rows with the same one.
- Line 39 reports a row with the wrong number of cells. It needs a row with a missing one.

Each line that did not run also leaves one way of its `if` without a test. That is why `BrPart` is 3 too.

```python
# from practice/m07/line-and-branch-coverage/solution/test_importer.py
def test_file_with_other_columns_is_refused(read):
    with pytest.raises(ValueError, match="products.csv must have the columns"):
        read("sku,name\nCAB-001,USB cable\n")


def test_repeated_sku_is_reported(read):
    result = read(HEADER + "CAB-001,USB cable,10,4\nCAB-001,Cable,1,0\n")
    assert result.problems == ["line 3: CAB-001 appears more than once"]


def test_row_with_a_missing_cell_is_reported(read):
    result = read(HEADER + "CAB-001,USB cable,10\n")
    assert result.problems == ["line 2: expected 4 columns"]
```

```text
$ python practice/check.py m07/line-and-branch-coverage --solution
Tests that pass on the correct code: 5
caught  m07-import-accepts-other-columns: a file with other columns is not refused
caught  import-keeps-repeated-sku: a repeated SKU in the file is not reported
caught  m07-import-ignores-missing-cells: a row with a missing cell stops the import
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

A row with an extra cell also reaches line 39, but the checker's defect for that line is about the missing one. A test that only calls `read` would make the line green in the table and would not notice a wrong message.

## What Coverage Does Not Prove

The coverage is complete before you add anything:

```text
$ python -m pytest -q --cov=stockroom.orders --cov-branch --cov-report= practice/m07/what-coverage-misses/start
..                                                                       [100%]
2 passed in 0.04s
```

```text
$ python -m coverage report --show-missing
Name                  Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------------------
stockroom/orders.py       6      0      2      0   100%
-----------------------------------------------------------------
TOTAL                     6      0      2      0   100%
```

And the checker finds 0 of 3 defects. Each `return` has two answers in one line. The tool records that the line ran, and not which of the two it returned. The two branches that it counts are the two results of `amount <= product.quantity`, and the suite has both.

```python
# from practice/m07/what-coverage-misses/solution/test_orders.py
def test_unpaid_order_is_held():
    assert decide_order(CABLE, 3, paid=False, backorder_allowed=False) == "hold"


def test_order_above_the_stock_is_rejected_without_backorder():
    assert decide_order(CABLE, 11, paid=True, backorder_allowed=False) == "reject"


def test_order_for_the_whole_stock_ships():
    assert decide_order(CABLE, 10, paid=True, backorder_allowed=False) == "ship"
```

```text
$ python practice/check.py m07/what-coverage-misses --solution
Tests that pass on the correct code: 5
caught  decision-ignores-payment: an unpaid order ships
caught  decision-ignores-backorder: every order without stock waits as a backorder
caught  decision-refuses-last-unit: an order for the whole stock does not ship
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

The first two tests cover the answers that were missing, `"hold"` and `"reject"`. The third uses the exact limit, 10 of 10: the defect there is in a value, and not in an answer. After the change, the table is the same, 100%. The number did not move, and the suite went from no defects found to three.

## Checking a Suite with Planted Defects

The text must appear exactly once so that the defect goes to the place that its author chose. If it appears nowhere, the file has changed and nothing would be planted: the suite would pass, and the defect would look like a survivor. If it appears twice, the change would touch two rules at once.

Many changes are good. These are the three of the checker:

- take `day = ?` out of the query, so an alert counts for every day;
- take `sku = ?` out of the query, so an alert counts for every product;
- take `OR IGNORE` out of `record`, so recording twice raises an error.

With the original suite all three survive: it has one product, one day and one call to `record`.

```python
# from practice/m07/planted-defects/solution/test_history.py
def test_an_alert_counts_only_for_its_day(history):
    history.record("CAB-001", FRIDAY)
    assert not history.was_sent("CAB-001", SATURDAY)


def test_an_alert_counts_only_for_its_product(history):
    history.record("CAB-001", FRIDAY)
    assert not history.was_sent("MOU-001", FRIDAY)


def test_recording_twice_changes_nothing(history):
    history.record("CAB-001", FRIDAY)
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", FRIDAY)
```

`SATURDAY` is `date(2027, 1, 16)`, written next to `FRIDAY`.

```text
$ python practice/check.py m07/planted-defects --solution
Tests that pass on the correct code: 4
caught  history-ignores-day: an alert counts for every day
caught  m07-history-ignores-product: an alert counts for every product
caught  m07-history-refuses-repeat: recording the same alert twice fails
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

If you changed `is not None` to `is None`, the original test already caught it. A good answer names the promise that each change breaks. In `record`, the promise is in the text of the function: "Recording it twice changes nothing."

## Flaky Tests

One of the runs that failed:

```text
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________ test_a_repeated_sku_appears_once _______________________
practice/m07/flaky-tests/start/test_sku_list.py:9: in test_a_repeated_sku_appears_once
    assert sku_list(skus) == "CAB-001, MOU-001"
E   AssertionError: assert 'MOU-001, CAB-001' == 'CAB-001, MOU-001'
E     
E     - CAB-001, MOU-001
E     + MOU-001, CAB-001
=========================== short test summary info ============================
FAILED practice/m07/flaky-tests/start/test_sku_list.py::test_a_repeated_sku_appears_once
1 failed in 0.02s
```

1. The order of a set. The two SKUs are the right ones, in the other order. Python may give a set of texts a different order each time it starts.
2. Replace `set(skus)` with `["MOU-001", "CAB-001"]` for a moment. The test then fails every time. With the two items in the opposite order, it passes every time. Nothing else changed, so the order is the cause.
3. In the function. A message that changes its order each day is hard to compare, and the test asks for the order of the SKUs:

```python
# from practice/m07/flaky-tests/solution/test_sku_list.py
def sku_list(skus):
    """Return each SKU once, for the text of a message."""
    return ", ".join(sorted(set(skus)))
```

```text
$ python -m pytest -q practice/m07/flaky-tests/solution
.                                                                        [100%]
1 passed in 0.01s
```

Comparing sets in the test would also stop the failure, but the message would still change. Do that only if nobody needs the order.

The two reports:

- A. The clock. Midnight came between the two readings of the date. Confirm it with a fixed date for the code and the following day for the test: the failure appears at any hour. Then pass one fixed date to both.
- B. A short timeout. Confirm it by measuring how long the process takes when the computer is free and when it is busy, and compare with 0.2 seconds. The limit exists only so that the test does not wait forever, so it can be much longer, such as 30 seconds. The test still ends as soon as the process does.

A good answer has a piece of evidence for each cause, and not only its name.

## Order-Dependent Tests

1. It needs help, because it fails alone:

```text
$ python -m pytest -q --tb=short practice/m07/order-dependence/start/test_products.py::test_order_without_stock_waits
F                                                                        [100%]
=================================== FAILURES ===================================
________________________ test_order_without_stock_waits ________________________
practice/m07/order-dependence/start/test_products.py:20: in test_order_without_stock_waits
    assert decide_order(product, 1, paid=False, backorder_allowed=True) == "backorder"
E   AssertionError: assert 'hold' == 'backorder'
E     
E     - backorder
E     + hold
=========================== short test summary info ============================
FAILED practice/m07/order-dependence/start/test_products.py::test_order_without_stock_waits
1 failed in 0.02s
```

2. `test_empty_product_needs_restock` helps it. `make_product` writes the changes in `DEFAULTS`, so `quantity=0` stays there for the next test. In the reverse order, the quantity that stays is 10.
3. `test_empty_product_needs_restock` and then `test_default_product_does_not_need_restock`:

```text
$ python -m pytest -q --tb=no practice/m07/order-dependence/start/test_products.py::test_empty_product_needs_restock practice/m07/order-dependence/start/test_products.py::test_default_product_does_not_need_restock
.F                                                                       [100%]
=========================== short test summary info ============================
FAILED practice/m07/order-dependence/start/test_products.py::test_default_product_does_not_need_restock
1 failed, 1 passed in 0.01s
```

In the file, `test_order_for_all_units_ships` comes between them and puts 10 back. In the reverse order, the test about the default product is the first. This dependence was invisible in both.

4. The factory must build a new dictionary, and the test must say that the stock is empty:

```python
# from practice/m07/order-dependence/solution/test_products.py
def make_product(**changes):
    """Return a product with the default values, except for the changes."""
    return Product(**{**DEFAULTS, **changes})
```

```python
# from practice/m07/order-dependence/solution/test_products.py
def test_order_without_stock_waits():
    product = make_product(quantity=0)
    assert decide_order(product, 1, paid=False, backorder_allowed=True) == "backorder"
```

```text
$ python practice/check.py m07/order-dependence --solution
Tests that pass on the correct code: 4
caught  restock-always: every product needs restock
caught  decision-refuses-last-unit: an order for the whole stock does not ship
caught  m02-backorder-needs-payment: an unpaid order without stock is rejected
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Correcting only the test with `quantity=0` is enough for the checker, and the second dependence stays. A good answer repairs `make_product`, which is what the tests share.

## Slow Suites

```python
# from practice/m07/slow-suites/solution/test_refusals.py
@pytest.fixture
def run(tmp_path, capsys):
    """Run a command in this process. Return its code, output and errors."""
    def run(*arguments):
        code = main(["--db", str(tmp_path / "stock.db"), *arguments])
        return code, *capsys.readouterr()
    return run


def test_list_of_an_empty_stock(run):
    assert run("list") == (0, "", "")


def test_remove_refuses_an_unknown_product(run):
    assert run("remove", "KEY-001", "1") == (1, "", "error: KEY-001 is not in the stock\n")


def test_receive_refuses_an_unknown_product(run):
    assert run("receive", "KEY-001", "1") == (1, "", "error: KEY-001 is not in the stock\n")


def test_the_process_ends_with_the_code_of_the_command(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"),
         "remove", "KEY-001", "1"], capture_output=True, timeout=30)
    assert result.returncode == 1
```

```text
$ python practice/check.py m07/slow-suites --solution
Tests that pass on the correct code: 4
caught  cli-errors-in-output: refused operations write the error to the normal output
caught  cli-always-succeeds: a refused operation ends with exit code 0
caught  m05-process-loses-exit-code: the process ends with exit code 0 after a refusal
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

With only `main`, `m05-process-loses-exit-code` survives. That defect is in `stockroom/__main__.py`, the file that turns the result of `main` into the exit code of the process. A test that calls `main` never goes through it, so one test must start the process.

One run of the solution:

```text
....                                                                     [100%]
============================= slowest 3 durations ==============================
0.05s call     practice/m07/slow-suites/solution/test_refusals.py::test_the_process_ends_with_the_code_of_the_command

(2 durations < 0.005s hidden.  Use -vv to show these durations.)
4 passed in 0.08s
```

Four tests, one process. The three rules about the output and the messages no longer pay for it. In your computer the numbers are others, and the test with the process is still the slowest.

A good answer shows the three defects found and the time before and after. If you kept the three tests with a process and only removed `skip`, the suite is complete, but it did not become faster.

## Judging the Health of a Suite

```python
# from practice/m07/suite-health/solution/test_stock.py
@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 1, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10


def test_to_restock_lists_only_low_products(stock):
    assert stock.to_restock() == ["MOU-001"]
```

```text
$ python practice/check.py m07/suite-health --solution
Tests that pass on the correct code: 3
caught  remove-ignores-amount: remove always takes one unit
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
caught  restock-always: every product needs restock
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

```text
$ python -m pytest -q practice/m07/suite-health/solution
...                                                                      [100%]
3 passed in 0.02s
```

1. Remove the pause. Nothing waits for it, and the tests pass without it.
2. Keep one case. With 2, 3 or 4 units, the same defects are found. The amount must not be 1, or `remove-ignores-amount` would survive. A case with all 10 units would be different, because it is a limit.
3. Keep the name and complete the test: after the refusal, the cable still has 10 units.
4. Compare the whole list. With `in`, extra products are never noticed.

| Question | Before | After |
|---|---|---|
| Defects | 1 of 3 | 3 of 3 |
| Cost | Five pauses of 0.05 s | No pause, and three tests to maintain |
| Trust | One name promised too much | Each name matches its `assert`, and both orders pass |

A sentence such as this one is a good end: "You can trust it for removing, for refused orders and for the restock list. It does not test repeated or unknown products." It says what the suite does not cover. "It is good now" does not. Fewer tests, more defects found: the number of tests was not the measure.

[Back to the guide](../../../README.md)
