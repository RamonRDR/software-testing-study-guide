# Arrange, Act, Assert

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Separate the preparation, the action and the check of a test

## Prerequisites

[assert and Its Failure Report](../assert-and-introspection/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Most tests have three parts, and a blank line between them makes each one visible:

- **Arrange**: prepare the data that the rule needs.
- **Act**: do the one thing that is being tested.
- **Assert**: compare the result with the expected value.

The middle part is the useful one. If a test has two actions, the first failed `assert` stops it, and you learn nothing about the second action. One action per test means that each rule reports for itself.

A test may have several `assert` lines, as long as they all check the result of the same action. And a short rule still fits in one line, as in `assert remove(cable, 3).quantity == 7`: the three parts are there, only closer together.

## Examples

`Stock` keeps several products and, unlike the rules, changes in place. The first test below has two actions. The other two have one action each. Every expectation is one unit too high on purpose:

```python
# practice/m01/arrange-act-assert/example/test_two_actions.py
from stockroom.rules import Product
from stockroom.stock import Stock

# Every expectation is one unit too high on purpose.


def make_stock():
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_and_remove():
    stock = make_stock()
    stock.receive("CAB-001", 5)
    cable = stock.get("CAB-001")
    assert cable.quantity == 16
    stock.remove("CAB-001", 3)
    cable = stock.get("CAB-001")
    assert cable.quantity == 13


def test_receive_adds_units():
    stock = make_stock()

    stock.receive("CAB-001", 5)

    cable = stock.get("CAB-001")
    assert cable.quantity == 16


def test_remove_takes_units():
    stock = make_stock()

    stock.remove("CAB-001", 3)

    cable = stock.get("CAB-001")
    assert cable.quantity == 8
```

```bash
python -m pytest -q --tb=short practice/m01/arrange-act-assert/example
```

## Expected results

```text
$ python -m pytest -q --tb=short practice/m01/arrange-act-assert/example
FFF                                                                      [100%]
=================================== FAILURES ===================================
___________________________ test_receive_and_remove ____________________________
practice/m01/arrange-act-assert/example/test_two_actions.py:16: in test_receive_and_remove
    assert cable.quantity == 16
E   AssertionError: assert 15 == 16
E    +  where 15 = Product(sku='CAB-001', name='USB cable', quantity=15, reorder_point=4).quantity
___________________________ test_receive_adds_units ____________________________
practice/m01/arrange-act-assert/example/test_two_actions.py:28: in test_receive_adds_units
    assert cable.quantity == 16
E   AssertionError: assert 15 == 16
E    +  where 15 = Product(sku='CAB-001', name='USB cable', quantity=15, reorder_point=4).quantity
___________________________ test_remove_takes_units ____________________________
practice/m01/arrange-act-assert/example/test_two_actions.py:37: in test_remove_takes_units
    assert cable.quantity == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
=========================== short test summary info ============================
FAILED practice/m01/arrange-act-assert/example/test_two_actions.py::test_receive_and_remove
FAILED practice/m01/arrange-act-assert/example/test_two_actions.py::test_receive_adds_units
FAILED practice/m01/arrange-act-assert/example/test_two_actions.py::test_remove_takes_units
3 failed in 0.03s
```

`test_receive_and_remove` stopped at 16. Its last line expects 13, which is also wrong, but it never ran, and the report does not mention it. The two separate tests failed one by one, and each name says which operation to look at.

## Common errors

Checking before the action and not after it: the test then confirms only the preparation. Adding "one more check" to a test that already exists, with a new action. Calculating the expected value with the code under test: write the number that comes from the rule. Adding comments such as `# Arrange` to every test: the blank lines are enough.

## Safety

Create the `Stock` inside each test, or in a helper function that returns a new one. A `Stock` shared by the whole file would carry the changes of one test into the next.

## Guided activity

`remove_all` takes units from several products at once. This test calls it and passes, but it catches no defect:

```python
# practice/m01/arrange-act-assert/start/test_remove_all.py
from stockroom.rules import Product
from stockroom.stock import Stock


def test_remove_all_takes_from_each_product():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
    assert stock.get("CAB-001").quantity == 10
    assert stock.get("MOU-001").quantity == 3
    stock.remove_all({"CAB-001": 4, "MOU-001": 2})
```

Mark where each of the three parts begins. Which one is in the wrong place? Fix the test in `practice/m01/arrange-act-assert/start`, calculate the expected quantities yourself, and run the checker:

```bash
python practice/check.py m01/arrange-act-assert
```

One of the defects changes only the first product. What does your test need to catch it? Compare with the [answer](../answers/README.md#arrange-act-assert).

## Summary

Prepare, do one thing, check its result. With one action per test, a failure points to one rule and does not hide another.

## Navigation

[Guide](../../../README.md) · [Previous: assert and Its Failure Report](../assert-and-introspection/README.md) · [Next: Names That Explain Behavior](../test-names/README.md)
