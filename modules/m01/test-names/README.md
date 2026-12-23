# Names That Explain Behavior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Name tests by the rule and the expected result, not by the function called

## Prerequisites

[Arrange, Act, Assert](../arrange-act-assert/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

The name of a test is the first thing that you read when it fails, often before the code. A useful name says two things: the situation and the expected result.

`test_needs_restock` only repeats the name of the function. When it fails, you still have to open the file to learn which rule broke. `test_product_at_the_reorder_point_needs_restock` already is the rule. Long names are fine here, because nobody has to call these functions.

A quick check: read the name without `test_` as a sentence. If it could be false, it is a good name. "Needs restock 2" cannot be true or false.

A name also has to be unique in its file. When Python finds two functions with the same name, the second replaces the first, and pytest never sees the one that was replaced.

## Examples

These two files have the same checks. Only the names change:

```python
# practice/m01/test-names/example/test_vague.py
from stockroom.rules import Product, needs_restock


def test_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True


def test_needs_restock_2():
    cable = Product("CAB-001", "USB cable", quantity=5, reorder_point=4)
    assert needs_restock(cable) is False
```

```python
# practice/m01/test-names/example/test_clear.py
from stockroom.rules import Product, needs_restock


def test_product_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True


def test_product_above_the_reorder_point_does_not_need_restock():
    cable = Product("CAB-001", "USB cable", quantity=5, reorder_point=4)
    assert needs_restock(cable) is False
```

Ask pytest for the list of tests:

```bash
python -m pytest -q --collect-only practice/m01/test-names/example
```

## Expected results

```text
$ python -m pytest -q --collect-only practice/m01/test-names/example
practice/m01/test-names/example/test_clear.py::test_product_at_the_reorder_point_needs_restock
practice/m01/test-names/example/test_clear.py::test_product_above_the_reorder_point_does_not_need_restock
practice/m01/test-names/example/test_vague.py::test_needs_restock
practice/m01/test-names/example/test_vague.py::test_needs_restock_2

4 tests collected in 0.01s
```

The names of `test_clear.py` can be read as a list of rules, without opening the file. Those of `test_vague.py` say which function is called, and the number 2 does not say what changes between the two tests.

## Common errors

Numbering tests: `test_remove_2` hides the reason why the second test exists. Copying a test and forgetting to rename it: the first one disappears without a warning. Naming a test by how the code works inside, such as `test_uses_less_or_equal`: the name becomes wrong when the code changes, even if the rule stays the same. Changing what a test expects and leaving the old name.

## Safety

Names appear in reports that other people may read. Do not put names of customers or other private data in them.

## Guided activity

This file has two checks for `remove`, both correct:

```python
# practice/m01/test-names/start/test_remove.py
from stockroom.rules import Product, remove


def test_remove():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0


def test_remove():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
```

See how many tests pytest finds, and run the checker:

```bash
python -m pytest -q --collect-only practice/m01/test-names/start
python practice/check.py m01/test-names
```

Which defect is missed, and why, if there is a check for it in the file? Change only the names in `practice/m01/test-names/start/test_remove.py`, so that each one says the situation and the expected result. Compare with the [answer](../answers/README.md#names-that-explain-behavior).

## Summary

Name the rule and the expected result, not the function. A repeated name makes a test disappear, so look at the number of tests.

## Navigation

[Guide](../../../README.md) · [Previous: Arrange, Act, Assert](../arrange-act-assert/README.md) · [Next: Selecting Which Tests to Run](../selecting-tests/README.md)
