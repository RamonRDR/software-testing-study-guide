# Testing Exceptions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Check the type and the relevant message of an expected exception

## Prerequisites

[Selecting Which Tests to Run](../selecting-tests/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Some rules say that an operation must be refused. In Stockroom, a refusal is an exception: removing 11 units from 10 raises `InsufficientStock`. To test it, put the call inside `with pytest.raises(InsufficientStock):`. The test passes if the call raises that exception, and fails if it raises nothing or a different one.

Two choices decide how much the test checks:

- **The type.** Use the exact one from the rule. `pytest.raises` also accepts the types derived from it, so `Exception` accepts almost any mistake in the code.
- **The message.** With `match`, the message must also fit. This matters when the type is common: in Stockroom, `ValueError` can come from the amount, from the SKU or from the name.

Keep only the call that must fail inside the `with` block. If another line raises the same type first, the test passes and the call never runs.

## Examples

The first test is good. The second expects a refusal that the rule does not ask for:

```python
# practice/m01/testing-exceptions/example/test_remove_errors.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove


def test_remove_refuses_more_than_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(InsufficientStock, match="has 10 units, cannot remove 11"):
        remove(cable, 11)


def test_remove_refuses_the_last_unit():
    # Wrong on purpose: the rule allows taking all 10 units.
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(InsufficientStock):
        remove(cable, 10)
```

This other test passes, but for the wrong reason:

```python
# practice/m01/testing-exceptions/example/test_wrong_reason.py
import pytest

from stockroom.rules import Product, remove


def test_remove_refuses_zero_units():
    with pytest.raises(ValueError):
        cable = Product("CAB-1", "USB cable", quantity=10, reorder_point=4)
        remove(cable, 0)
        assert cable.quantity == 999
```

```bash
python -m pytest -q practice/m01/testing-exceptions/example/test_remove_errors.py
python -m pytest -q practice/m01/testing-exceptions/example/test_wrong_reason.py
```

The text in `match` is a regular expression, a pattern for text, and pytest searches for it anywhere in the message. It is not a comparison of the whole message, as this session shows:

```pycon
>>> import re
>>> message = "CAB-001 has 10 units, cannot remove 11"
>>> re.search("cannot remove 1", message) is not None
True
>>> re.search("cannot remove 1$", message) is not None
False
```

The pattern that ends in 1 also accepts 11. The sign `$` means "the end of the text".

## Expected results

```text
$ python -m pytest -q practice/m01/testing-exceptions/example/test_remove_errors.py
.F                                                                       [100%]
=================================== FAILURES ===================================
______________________ test_remove_refuses_the_last_unit _______________________

    def test_remove_refuses_the_last_unit():
        # Wrong on purpose: the rule allows taking all 10 units.
        cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
>       with pytest.raises(InsufficientStock):
E       Failed: DID NOT RAISE InsufficientStock

practice/m01/testing-exceptions/example/test_remove_errors.py:16: Failed
=========================== short test summary info ============================
FAILED practice/m01/testing-exceptions/example/test_remove_errors.py::test_remove_refuses_the_last_unit
1 failed, 1 passed in 0.02s
```

"DID NOT RAISE" is the failure for an exception that did not come. The other file passes:

```text
$ python -m pytest -q practice/m01/testing-exceptions/example/test_wrong_reason.py
.                                                                        [100%]
1 passed in 0.01s
```

But `CAB-1` is not a valid SKU, so `Product` raised its own `ValueError`. The block ended there. `remove` was never called, and neither was the `assert` that expects 999. With `match="amount must be at least 1"`, this test would have failed and shown the real message.

## Common errors

Preparing data inside the `with` block. Writing an `assert` inside the block, after the call that fails: it never runs. Using `pytest.raises(Exception)`. Copying the whole message into `match`: the test breaks with each change of wording, so match only the part that the rule cares about. Forgetting that signs such as `.`, `(` and `+` have a special meaning in a regular expression: `re.escape` turns a text into a pattern that means exactly that text.

## Safety

A message often shows data to help the reader. Check that it helps, and never put passwords or private data in an exception, because it ends up in logs and test reports.

## Guided activity

These two tests pass, and the checker shows what they miss:

```python
# practice/m01/testing-exceptions/start/test_errors.py
import pytest

from stockroom.rules import Product, receive, remove


def test_receive_refuses_zero_units():
    with pytest.raises(ValueError):
        cable = Product("CAB-1", "USB cable", quantity=10, reorder_point=4)
        receive(cable, 0)


def test_remove_refuses_more_than_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(Exception):
        remove(cable, 11)
```

```bash
python practice/check.py m01/testing-exceptions
```

```text
$ python practice/check.py m01/testing-exceptions
Tests that pass on the correct code: 2
MISSED  m01-receive-accepts-zero: receive accepts zero units
MISSED  m01-remove-loses-its-error: remove no longer raises InsufficientStock
MISSED  m01-error-shows-wrong-stock: the InsufficientStock message shows the wrong stock
Planted defects caught: 0 of 3
```

For each test, say what makes it pass when the rule is broken. Then fix the file in `practice/m01/testing-exceptions/start`: the right type, the relevant part of the message, and only one call inside each block. Compare with the [answer](../answers/README.md#testing-exceptions).

## Summary

Expect the exact type, match the part of the message that matters, and leave only the call that must fail inside the block.

## Navigation

[Guide](../../../README.md) · [Previous: Selecting Which Tests to Run](../selecting-tests/README.md) · [Next: Comparing Numbers and Collections](../comparing-values/README.md)
