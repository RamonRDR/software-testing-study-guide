# Reading a Traceback

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Locate the origin of a failure in a traceback with several calls and causes

## Prerequisites

[Fast and Reliable Integration Tests](../../../modules/m05/reliable-integration/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A traceback is the list of calls that were open when an exception was raised. Each step shows a file, a line number and the code of that line. The first step is your test, the last one is the line that raised the exception, and the line with `E` says what happened.

Sometimes there are two exceptions, one after the other. This happens when the code catches an error and another one is raised. A sentence between them says how they are related:

- "The above exception was the direct cause of the following exception": the code wrote `raise ... from error`, to explain the first problem in better words.
- "During handling of the above exception, another exception occurred": the code that was handling the first problem raised an error of its own. Often this is a second defect.

In both cases the first exception is printed at the top, beginning at the `try` that caught it and not at your test. The last line tells you what the program said at the end. The origin is above that sentence.

## Examples

The previous version of a program saved the quantity as text, `"10"`. This test loads such a file with `load`:

```python
# practice/m06/reading-tracebacks/example/test_old_file.py
import json

from stockroom.storage import load


def write_old_file(path):
    """Write the products as the previous version of the program did."""
    product = {"sku": "CAB-001", "name": "USB cable", "quantity": "10", "reorder_point": 4}
    path.write_text(json.dumps([product]), encoding="utf-8")


def test_a_file_of_the_previous_version_loads(tmp_path):
    path = tmp_path / "stock.json"
    write_old_file(path)
    assert load(path).get("CAB-001").quantity == 10
```

```bash
python -m pytest -q --tb=short practice/m06/reading-tracebacks/example
```

## Expected results

```text
$ python -m pytest -q --tb=short practice/m06/reading-tracebacks/example
F                                                                        [100%]
=================================== FAILURES ===================================
__________________ test_a_file_of_the_previous_version_loads ___________________
stockroom/storage.py:22: in load
    return Stock(Product(**item) for item in items)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
stockroom/stock.py:12: in __init__
    for product in products:
stockroom/storage.py:22: in <genexpr>
    return Stock(Product(**item) for item in items)
                 ^^^^^^^^^^^^^^^
stockroom/rules.py:26: in __post_init__
    _require_whole_number("quantity", self.quantity, minimum=0)
stockroom/rules.py:38: in _require_whole_number
    raise TypeError(f"{field} must be a whole number")
E   TypeError: quantity must be a whole number

The above exception was the direct cause of the following exception:
practice/m06/reading-tracebacks/example/test_old_file.py:16: in test_a_file_of_the_previous_version_loads
    assert load(path).get("CAB-001").quantity == 10
           ^^^^^^^^^^
stockroom/storage.py:24: in load
    raise ValueError(f"{path.name} is not a valid stock file") from error
E   ValueError: stock.json is not a valid stock file
=========================== short test summary info ============================
FAILED practice/m06/reading-tracebacks/example/test_old_file.py::test_a_file_of_the_previous_version_loads
1 failed in 0.03s
```

Read it in three moves:

1. **The end.** "stock.json is not a valid stock file". This is true, but it does not say what is wrong with the file.
2. **The sentence in the middle.** It is a direct cause, so the reason is above.
3. **The end of the upper part.** "quantity must be a whole number", raised in `rules.py`, line 38. The step before it shows which value was checked: `self.quantity`.

The line that raised the exception is not always the line with the defect. Here `rules.py` is right to refuse a text. The wrong value came from the file, which `write_old_file` wrote.

## Common errors

Reading only the last line and searching for the problem in `storage.py`. Changing the line that raised the exception, only because the traceback points to it: first ask where the bad value came from. Hiding the reason in your own code: a new exception with no `from error` still shows the first one, but as an accident during the handling, and not as the cause.

## Safety

A traceback can show values and paths of folders. Before you paste one in a public place, read it and remove data of people, passwords and the names of your folders.

## Guided activity

This file writes one line for each SKU of a list, and its test fails:

```python
# practice/m06/reading-tracebacks/start/test_stock_lines.py
from stockroom.rules import Product
from stockroom.stock import Stock, UnknownProduct


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def read_skus(text):
    """Return the SKUs of a list separated by commas."""
    return text.split(",")


def stock_lines(stock, skus):
    """Return one line for each SKU, also for the unknown ones."""
    lines = []
    for sku in skus:
        try:
            lines.append(f"{sku}: {stock.get(sku).quantity} units")
        except UnknownProduct as error:
            lines.append("not found: " + error)
    return lines


def test_one_line_for_each_sku():
    skus = read_skus("CAB-001, MOU-001")
    assert stock_lines(make_stock(), skus) == ["CAB-001: 10 units", "MOU-001: 3 units"]
```

```bash
python -m pytest -q --tb=short practice/m06/reading-tracebacks/start
```

Before you change anything, answer with the traceback:

1. Which exception came first, and in which file was it raised?
2. What does the sentence between the two exceptions tell you?
3. There are two defects. In which function is each one?

Then correct both, and write a test for a SKU that is not in the stock. Which defect would stay hidden without this new test? Compare with the [answer](../answers/README.md#reading-a-traceback).

## Summary

Start at the end to know what happened, and go up to find where it began. When there are two exceptions, the origin is in the first one.

## Navigation

[Guide](../../../README.md) · [Next: Debugging with pdb](../debugging-with-pdb/README.md)
