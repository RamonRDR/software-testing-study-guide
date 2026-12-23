# Why Test Software

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain what an automated test proves, what it cannot prove and when it is worth writing

## Prerequisites

None to read this lesson. The examples assume that you can read a Python function.

## Concepts

An automated test is code that runs other code with inputs you chose and compares the result with the one you expect. If they differ, the test fails and tells you where.

A passing test proves something small and useful: with these inputs, in this environment, the code gave the expected result now. It does not prove that other inputs work, that the expected result is what the business needs, or that there are no defects.

A test is worth writing when a mistake would cost more than the test:

- the code makes a decision, such as a limit or a condition;
- the code changes often, or several people change it;
- a defect was found there, and it must not come back.

It is rarely worth it for a script that you run once, or to check what Python itself already guarantees.

## Examples

Stockroom is the fictional inventory of this guide. One of its rules says that a product needs restock when its quantity is at or below its reorder point. In the code, that is `product.quantity <= product.reorder_point`. Two tests for this rule:

```python
# practice/m00/why-test/example/test_restock.py
from stockroom.rules import Product, needs_restock


def test_below_the_reorder_point():
    cable = Product("CAB-001", "USB cable", quantity=3, reorder_point=4)
    assert needs_restock(cable) is True


def test_at_the_reorder_point():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True
```

Now suppose that someone writes `<` instead of `<=`. With 3 units, both versions answer that the product needs restock, so the first test still passes. With 4 units, only the correct version does, so the second test fails. One rule, two tests, and only one of them finds this defect.

## Expected results

With the correct rule, both tests pass. You will run this command after you prepare the environment in the next lesson:

```text
$ python -m pytest -q practice/m00/why-test/example
..                                                                       [100%]
2 passed in 0.01s
```

Two passing tests say that the rule holds for 3 and for 4 units. They say nothing about 5 units: a rule that always asks for restock would also pass here.

## Common errors

Counting tests instead of asking which defect each one would find. Reading a passing suite as proof that there are no defects. Copying the result of the code into the test: if the code is wrong, the test only confirms the mistake. Take the expected result from the rule.

## Safety

A test runs real code. A test that deletes files or calls a service really does it. Here the rules only calculate, and the data is fictional.

## Guided activity

For each case, decide whether you would write an automated test, and which defect it would find:

1. A function that applies a discount only to orders above a certain value.
2. A script that renames twelve photos and will be deleted today.
3. A report that showed the wrong total last month and was fixed.
4. Checking that `len([1, 2])` returns 2.

Then compare with the [answer](../answers/README.md#why-test-software).

## Summary

A test shows that chosen inputs give the expected result. Write it where a mistake is likely or expensive, and always know which defect it would find.

## Navigation

[Guide](../../../README.md) · [Next: Virtual Environment and Pinned Dependencies](../python-environment/README.md)
