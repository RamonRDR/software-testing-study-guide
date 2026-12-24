# Command-Line Options

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Options that you write after `python -m pytest` to choose tests and to control the report. Run the commands in the `stockroom` folder.

## Node ID `::`

**Purpose:** Runs exactly one test. Copy the address from a `FAILED` line. Without the brackets of a case, all the cases of a parametrized test run.

**Signature:** `python -m pytest path/file.py::test_name`

**Example:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q practice/m10/command-line-options/test_moves.py::test_receive_adds_units
def test_receive_adds_units():
    assert receive(CABLE, 5).quantity == 15
```

**Lesson:** [Selecting Which Tests to Run](../../modules/m01/selecting-tests/README.md)

## `-k`

**Purpose:** Selects tests by pieces of their names, joined with `and`, `or` and `not`. It also searches the names of files, folders and markers, so it may select more than you expect.

**Signature:** `-k EXPRESSION`

**Example:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q -k "restock and not low" practice/m10/command-line-options
def test_full_product_needs_no_restock():
    assert needs_restock(CABLE) is False
```

**Lesson:** [Selecting Which Tests to Run](../../modules/m01/selecting-tests/README.md)

## `-m`

**Purpose:** Selects tests by marker, for example to leave out the slow ones while you program. The tests left out protect nothing until some other run includes them.

**Signature:** `-m MARKEXPR`

**Example:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q -m "not slow" practice/m10/command-line-options
@pytest.mark.slow
def test_many_small_deliveries():
    cable = CABLE
    for _ in range(10_000):
        cable = receive(cable, 1)
    assert cable.quantity == 10_010
```

**Lesson:** [Markers, skip and xfail](../../modules/m01/markers-skip-xfail/README.md), [Fast and Reliable Integration Tests](../../modules/m05/reliable-integration/README.md)

## `--collect-only`

**Purpose:** Lists the selected tests without running them. Use it to check an expression before you trust it.

**Signature:** `--collect-only`, `--co`

**Example:**

```text
$ python -m pytest -q --collect-only -k restock practice/m10/command-line-options
practice/m10/command-line-options/test_moves.py::test_full_product_needs_no_restock
practice/m10/command-line-options/test_moves.py::test_low_product_needs_restock

2/6 tests collected (4 deselected) in 0.01s
```

**Lesson:** [Selecting Which Tests to Run](../../modules/m01/selecting-tests/README.md)

## `-x`

**Purpose:** Stops at the first failure, so that you work on one problem at a time. The number of failures in the summary is then not the total.

**Signature:** `-x`, `--exitfirst`

**Example:**

```text
$ python -m pytest -q -x --tb=short practice/m10/command-line-options
.F
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m10/command-line-options/test_moves.py:17: in test_remove_takes_units
    assert remove(CABLE, 3).quantity == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)
=========================== short test summary info ============================
FAILED practice/m10/command-line-options/test_moves.py::test_remove_takes_units
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 1 passed in 0.02s
```

**Lesson:** [The Daily Test Loop](../../modules/m00/daily-test-loop/README.md)

## `--lf`

**Purpose:** Runs only the tests that failed last time, while you correct them. If none failed, it runs all of them. Finish with a run without this option.

**Signature:** `--lf`, `--last-failed`

**Example:**

```text
$ python -m pytest -q --tb=no --lf practice/m10/command-line-options
F                                                                        [100%]
=========================== short test summary info ============================
FAILED practice/m10/command-line-options/test_moves.py::test_remove_takes_units
1 failed in 0.01s
```

**Lesson:** [The Daily Test Loop](../../modules/m00/daily-test-loop/README.md), [Selecting Which Tests to Run](../../modules/m01/selecting-tests/README.md)

## `--tb`

**Purpose:** Chooses how much of each failure is shown. Use `short` for many failures and `no` to see only the summary, but read one failure in full before you correct it.

**Signature:** `--tb=style`, `style`: `auto`, `long`, `short`, `line`, `native`, `no`

**Example:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q --tb=line practice/m10/command-line-options
def test_remove_takes_units():
    # Wrong on purpose: 3 units leave 7, and this page uses the failure.
    assert remove(CABLE, 3).quantity == 8
```

**Lesson:** [assert and Its Failure Report](../../modules/m01/assert-and-introspection/README.md), [Reading a Traceback](../../modules/m06/reading-tracebacks/README.md)

## `-r`

**Purpose:** Adds lines to the final summary. With `-ra`, each skipped test and each expected failure appears with its reason, and only the tests that passed are left out.

**Signature:** `-r chars`, `chars`: `f`, `E`, `s`, `x`, `X`, `p`, `P`, `a`, `A`, `w`, `N`

**Example:**

```text
$ python -m pytest -q -ra --tb=no practice/m10/command-line-options
.Fs...                                                                   [100%]
=========================== short test summary info ============================
SKIPPED [1] practice/m10/command-line-options/test_moves.py:20: no supplier list yet
FAILED practice/m10/command-line-options/test_moves.py::test_remove_takes_units
1 failed, 4 passed, 1 skipped in 0.03s
```

**Lesson:** [Reading Reports and Exit Codes](../../modules/m01/reading-reports/README.md)

## `-q`

**Purpose:** Shortens the output: the header disappears, and only the letters, the failures and the summary remain. It changes only the report, never the result.

**Signature:** `-q`, `--quiet`

**Example:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q --tb=no practice/m10/command-line-options
```

**Lesson:** [Your First Test](../../modules/m00/first-test/README.md)

## `--durations`

**Purpose:** Shows the N slowest steps, or all of them with 0. Those below the minimum are hidden. Preparation, test and cleanup are timed separately, so a slow fixture appears as `setup`.

**Signature:** `--durations=N`, `--durations-min=N`

**Example:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q --durations=3 --durations-min=0.01 practice/m10/command-line-options
```

**Lesson:** [Slow Suites](../../modules/m07/slow-suites/README.md)

## Run the examples

One test fails on purpose, and another is skipped:

```text
$ python -m pytest -q --tb=short practice/m10/command-line-options
.Fs...                                                                   [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m10/command-line-options/test_moves.py:17: in test_remove_takes_units
    assert remove(CABLE, 3).quantity == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)
=========================== short test summary info ============================
FAILED practice/m10/command-line-options/test_moves.py::test_remove_takes_units
1 failed, 4 passed, 1 skipped in 0.04s
```

## Navigation

[Guide](../../README.md) · [Next: Configuration Options](../configuration-options/README.md)
