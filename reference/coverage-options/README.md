# Coverage Options

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Options that show which code the tests ran. Coverage finds code that no test touches, but it does not prove that the results are checked.

## `--cov`

**Purpose:** Measures the code of one package or module while the tests run. Write the import name, such as `stockroom.purchasing`. The path of a file collects no data.

**Signature:** `--cov=SOURCE`

**Example:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing practice/m10/coverage-options
def test_full_boxes():
    assert boxes_to_order(MOUSE, target=15, box=6) == 2
```

**Lesson:** [Line and Branch Coverage](../../modules/m07/line-and-branch-coverage/README.md)

## `--cov-branch`

**Purpose:** Also counts the two ways out of each decision. Without it, an `if` with no `else` counts as covered even when its condition is always true in the tests.

**Signature:** `--cov-branch`

**Example:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing --cov-branch practice/m10/coverage-options
def test_the_last_box_is_not_full():
    assert boxes_to_order(MOUSE, target=16, box=6) == 3
```

**Lesson:** [Line and Branch Coverage](../../modules/m07/line-and-branch-coverage/README.md)

## `--cov-report`

**Purpose:** Chooses the report. `term-missing` adds the numbers of the lines that no test ran, which is what you need to act. An empty value shows no report.

**Signature:** `--cov-report=TYPE`, `TYPE`: `term`, `term-missing`, `html`, `xml`, `json`, ...

**Example:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing --cov-report=term-missing tests/test_purchasing.py
```

**Lesson:** [Line and Branch Coverage](../../modules/m07/line-and-branch-coverage/README.md)

## `--cov-append`

**Purpose:** Adds the data of this run to the data of the previous one. Without it, each run starts from zero. Old data can make untested code look covered.

**Signature:** `--cov-append`

**Example:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing --cov-report= practice/m10/coverage-options
# python -m pytest -q --cov=stockroom.purchasing --cov-append tests/test_purchasing.py
```

**Lesson:** [Line and Branch Coverage](../../modules/m07/line-and-branch-coverage/README.md)

## `--cov-fail-under`

**Purpose:** Makes the run fail when the total is below the number. Use it to notice a fall, not as a goal: tests without a useful `assert` raise the number too.

**Signature:** `--cov-fail-under=MIN`

**Example:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing --cov-fail-under=90 tests/test_purchasing.py
```

**Lesson:** [What Coverage Does Not Prove](../../modules/m07/what-coverage-misses/README.md), [Judging the Health of a Suite](../../modules/m07/suite-health/README.md)

## `--no-cov`

**Purpose:** Turns off the measurement for one run, for example when `addopts` always asks for it and you want to use the debugger.

**Signature:** `--no-cov`

**Example:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing --no-cov tests/test_purchasing.py
```

**Lesson:** [Line and Branch Coverage](../../modules/m07/line-and-branch-coverage/README.md), [Debugging with pdb](../../modules/m06/debugging-with-pdb/README.md)

## `coverage report`

**Purpose:** Shows the table again from the last data, without running the tests. If you changed the code after the run, the line numbers may be wrong.

**Signature:** `python -m coverage report [options] [modules]`

**Example:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m coverage report --show-missing --include=stockroom/purchasing.py
```

**Lesson:** [Line and Branch Coverage](../../modules/m07/line-and-branch-coverage/README.md)

## Run the examples

The tests of this page miss two lines of `purchasing.py`: the refusal of a target that is too low, in line 13, and the product that needs no order, in line 15:

```text
$ python -m pytest -q --cov=stockroom.purchasing --cov-branch --cov-report= practice/m10/coverage-options
..                                                                       [100%]
2 passed in 0.03s
```

```text
$ python -m coverage report --show-missing
Name                      Stmts   Miss Branch BrPart  Cover   Missing
---------------------------------------------------------------------
stockroom/purchasing.py      10      2      4      2    71%   13, 15
---------------------------------------------------------------------
TOTAL                        10      2      4      2    71%
```

## Navigation

[Guide](../../README.md) · [Previous: Debugging Tools](../debugging-tools/README.md)
