# Watching a Test Fail

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Make a test fail on purpose to confirm that it can detect a defect

## Prerequisites

[Your First Test](../first-test/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A test that has never failed has not shown that it can. It may check nothing: a missing `assert`, a function that pytest never ran, an input that hides the defect. Before you trust a new test, watch it fail once.

There are two ways to do it:

- **Change the expectation.** Quick, and it shows that the `assert` runs and that you can read the message.
- **Break the code.** Stronger, because it shows that the test finds a real defect in the rule.

After either one, undo the change and see the test pass again.

## Examples

This file has a wrong expectation on purpose. Removing 3 of 10 leaves 7, not 8:

```python
# practice/m00/watching-a-test-fail/example/test_wrong_expectation.py
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 8
```

The second command breaks the code instead. It plants a defect in a copy, `remove` always takes one unit, and runs the project's own tests of the rules against it:

```bash
python -m pytest -q practice/m00/watching-a-test-fail/example
python practice/check.py tests/test_rules.py --show remove-ignores-amount
```

## Expected results

```text
$ python -m pytest -q practice/m00/watching-a-test-fail/example
F                                                                        [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________

    def test_remove_takes_units():
        cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
>       assert remove(cable, 3).quantity == 8
E       AssertionError: assert 7 == 8
E        +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
E        +    where Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)

practice/m00/watching-a-test-fail/example/test_wrong_expectation.py:7: AssertionError
=========================== short test summary info ============================
FAILED practice/m00/watching-a-test-fail/example/test_wrong_expectation.py::test_remove_takes_units
1 failed in 0.02s
```

Read the failure in this order: the last line says how many failed; the line with `>` is the `assert` that stopped the test; the lines with `E` show the values, 7 obtained and 8 expected. Here the test is wrong, not the code.

```text
$ python practice/check.py tests/test_rules.py --show remove-ignores-amount
.FF.........................                                             [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
suite/test_rules.py:18: in test_remove_takes_units
    assert remove(make_product(quantity=10), 3).quantity == 7
E   AssertionError: assert 9 == 7
E    +  where 9 = Product(sku='CAB-001', name='USB cable', quantity=9, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=9, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)
E    +      where Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4) = make_product(quantity=10)
_______________________ test_remove_can_empty_the_stock ________________________
suite/test_rules.py:22: in test_remove_can_empty_the_stock
    assert remove(make_product(quantity=10), 10).quantity == 0
E   AssertionError: assert 9 == 0
E    +  where 9 = Product(sku='CAB-001', name='USB cable', quantity=9, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=9, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 10)
E    +      where Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4) = make_product(quantity=10)
=========================== short test summary info ============================
FAILED suite/test_rules.py::test_remove_takes_units - AssertionError: assert ...
FAILED suite/test_rules.py::test_remove_can_empty_the_stock - AssertionError:...
2 failed, 26 passed in 0.04s
```

Two tests noticed the defect. In the first one the expected value, 7, is right, and the code returned 9. The message is similar in both cases. pytest shows that the two sides differ; deciding which side is wrong is your job, and the rule is what decides.

## Common errors

Changing the expected value until the test passes, without asking which side is wrong. Breaking the code and forgetting to undo it. Seeing an import error and thinking that the test failed for the right reason: the failure must come from the `assert` that checks the rule.

## Safety

When you break the code by hand, make sure that `stockroom/rules.py` has no other changes, and undo it with `git restore stockroom/rules.py`. That command discards every change in that file. The checker avoids the risk, because it only breaks a copy.

## Guided activity

This test passes, but it finds none of the planted defects:

```python
# practice/m00/watching-a-test-fail/start/test_restock.py
from stockroom.rules import Product, needs_restock


def test_low_stock_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=1, reorder_point=4)
    assert needs_restock(cable) is True
```

Run the checker and see the result:

```bash
python practice/check.py m00/watching-a-test-fail
```

```text
$ python practice/check.py m00/watching-a-test-fail
Tests that pass on the correct code: 1
MISSED  restock-ignores-reorder-point: a product at its reorder point does not need restock
MISSED  restock-always: every product needs restock
Planted defects caught: 0 of 2
```

Change the file in `practice/m00/watching-a-test-fail/start` until both defects are caught. You may write more than one test. Compare with the [answer](../answers/README.md#watching-a-test-fail).

## Summary

See each new test fail at least once, for the right reason. A test that stays green when the rule is broken is not checking that rule.

## Navigation

[Guide](../../../README.md) · [Previous: Your First Test](../first-test/README.md) · [Next: Test Files and Project Layout](../test-layout/README.md)
