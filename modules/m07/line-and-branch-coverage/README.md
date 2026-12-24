# Line and Branch Coverage

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Measure line and branch coverage and read the missing parts

## Prerequisites

[Finding the Commit with git bisect](../../../modules/m06/bisecting-history/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Coverage tells you which parts of the code ran during the tests. It is useful for one question above all: what did no test ever run?

There are two measures:

- **Line coverage** marks each line that ran.
- **Branch coverage** also looks at the ways out of each decision. An `if` has two: the condition is true, or it is false. A branch is one of these ways.

The difference appears with an `if` that has no `else`. When the condition is true, every line runs, and line coverage is satisfied. Nobody tried the other way, in which the code skips the `if`.

The guide uses `pytest-cov`, which is already in your environment. `--cov` names the module to measure and `--cov-branch` adds the branches.

## Examples

`label` writes the text of a shelf label. It cuts long names and marks low stock:

```python
# from stockroom/labels.py
def label(p, w=20, f=0):
    s = p.name.strip().upper()
    if len(s) > w:
        s = s[:w - 1] + "."
    if f == 1:
        s = s + " x" + str(p.quantity)
    else:
        if p.quantity == 0:
            s = "OUT " + s
        elif p.quantity <= p.reorder_point:
            s = "* " + s
    return p.sku[4:] + " " + s
```

These three tests run every line of it:

```python
# practice/m07/line-and-branch-coverage/example/test_labels.py
from stockroom.labels import label
from stockroom.rules import Product


def cable(quantity):
    return Product("CAB-001", "USB cable with two metres", quantity=quantity, reorder_point=4)


def test_box_label_shows_the_units():
    assert label(cable(10), f=1) == "001 USB CABLE WITH TWO . x10"


def test_empty_shelf_is_marked():
    assert label(cable(0)) == "001 OUT USB CABLE WITH TWO ."


def test_low_stock_is_marked():
    assert label(cable(4)) == "001 * USB CABLE WITH TWO ."
```

The first command measures and stores the result in a file. The second shows it. `--cov-report=`, with nothing after it, stops the first from showing its own table:

```bash
python -m pytest -q --cov=stockroom.labels --cov-branch --cov-report= practice/m07/line-and-branch-coverage/example/test_labels.py
python -m coverage report --show-missing
```

## Expected results

```text
$ python -m pytest -q --cov=stockroom.labels --cov-branch --cov-report= practice/m07/line-and-branch-coverage/example/test_labels.py
...                                                                      [100%]
3 passed in 0.05s
```

```text
$ python -m coverage report --show-missing
Name                  Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------------------
stockroom/labels.py      11      0      8      2    89%   6->8, 13->15
-----------------------------------------------------------------
TOTAL                    11      0      8      2    89%
```

`Stmts` counts the lines of code, and `Miss` the ones that did not run: none. `Branch` counts the ways out of the four `if`, and `BrPart` the decisions that went only one way. Here there are two, and `Missing` says which:

- `6->8`: the code never went from line 6 directly to line 8. No name was short enough to stay whole.
- `13->15`: the code never went from line 13 directly to line 15. No product had enough stock.

The most common label, a short name with enough stock, was never tested. If someone changed that `elif` to `else`, every product with stock would be marked as low, and the three tests would still pass. One test covers both ways:

```python
# practice/m07/line-and-branch-coverage/example/test_plain_label.py
from stockroom.labels import label
from stockroom.rules import Product


def test_short_name_with_enough_stock_has_no_mark():
    mouse = Product("MOU-001", "Mouse", quantity=9, reorder_point=5)
    assert label(mouse) == "001 MOUSE"
```

```bash
python -m pytest -q --cov=stockroom.labels --cov-branch --cov-report= practice/m07/line-and-branch-coverage/example
python -m coverage report --show-missing
```

```text
$ python -m pytest -q --cov=stockroom.labels --cov-branch --cov-report= practice/m07/line-and-branch-coverage/example
....                                                                     [100%]
4 passed in 0.04s
```

```text
$ python -m coverage report --show-missing
Name                  Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------------------
stockroom/labels.py      11      0      8      0   100%
-----------------------------------------------------------------
TOTAL                    11      0      8      0   100%
```

## Common errors

Reading only the percentage: 89% does not say what is missing, and the last column does. Measuring without `--cov-branch` and concluding that nothing is missing: here the table would show 100%. Writing a test that only calls the function to paint a line: it also needs an `assert` on the result. Confusing `22` with `13->15`: the first is a line that did not run, and the second is a way that nobody took.

## Safety

The result is stored in a file called `.coverage`, in the folder where you run the command. Git ignores it here, and you can delete it. Reports show the names of your files, so think before you publish one from a private project.

## Guided activity

The suite in `practice/m07/line-and-branch-coverage/start` tests the importer of CSV files with two cases:

```python
# from practice/m07/line-and-branch-coverage/start/test_importer.py
def test_good_row_is_imported(read):
    result = read(HEADER + "CAB-001,USB cable,10,4\n")
    assert [product.sku for product in result.products] == ["CAB-001"]


def test_quantity_must_be_a_whole_number(read):
    result = read(HEADER + "CAB-001,USB cable,ten,4\n")
    assert result.problems == ["line 2: quantity must be a whole number"]
```

Measure it:

```bash
python -m pytest -q --cov=stockroom.importer --cov-branch --cov-report= practice/m07/line-and-branch-coverage/start
python -m coverage report --show-missing
```

Open `stockroom/importer.py` at each number of the last column. Before you write any test, note which file content would reach that line. Then add one test for each, with an `assert` on the message, and finish when the checker finds the three defects:

```bash
python practice/check.py m07/line-and-branch-coverage
```

In daily work, `--cov-report=term-missing` shows the same table at the end of the pytest command, below a line with your system and Python version. Compare with the [answer](../answers/README.md#line-and-branch-coverage).

## Summary

Measure with branches, go straight to the column of what is missing, and ask which input would reach it. A line or a way that never ran is a rule that nobody tested.

## Navigation

[Guide](../../../README.md) · [Next: What Coverage Does Not Prove](../what-coverage-misses/README.md)
