# Your First Test

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write, run and read one passing test for a stock rule

## Prerequisites

[The Stockroom Project](../the-stockroom-project/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

In pytest, a test is a function. Three things make it work:

- the file name starts with `test_`, so pytest finds the file;
- the function name starts with `test_`, so pytest finds the function;
- the `assert` line states what must be true. If it is false, the test fails.

A good first test has one rule, inputs that you can calculate in your head and a name that says what the rule is.

## Examples

The rule: receiving adds units. A product with 10 units that receives 5 must have 15.

```python
# practice/m00/first-test/example/test_receive.py
from stockroom.rules import Product, receive


def test_receive_adds_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(cable, 5).quantity == 15
```

Read it from top to bottom. The import brings the code to be tested. The first line of the function prepares a product. The second calls the rule and compares the result with 15, a number that came from the rule and not from running the code.

```bash
python -m pytest -q practice/m00/first-test/example
```

## Expected results

```text
$ python -m pytest -q practice/m00/first-test/example
.                                                                        [100%]
1 passed in 0.01s
```

Each dot is a test that passed. The option `-q` shortens the output, and the path tells pytest where to look. The last line is the one to read first: how many passed, how many failed.

## Common errors

"no tests ran": the file or the function does not start with `test_`. Writing `receive(cable, 5).quantity == 15` without `assert`: the comparison is calculated and thrown away, so the test always passes. Using `print` and reading the screen: then the check depends on you, not on the test.

## Safety

Write your tests in the `start` folder of each exercise. The checker works on a temporary copy, so it does not change your files.

## Guided activity

Open `practice/m00/first-test/start/test_remove.py` and write one test for the rule that removing takes units:

```python
# practice/m00/first-test/start/test_remove.py
from stockroom.rules import Product, remove

# Write one test here: removing 3 units from a product with 10 leaves 7.
```

Run your test, and then the checker:

```bash
python -m pytest -q practice/m00/first-test/start
python practice/check.py m00/first-test
```

The checker first runs your test on the correct code, where it must pass. Then it plants known defects in a copy of `rules.py`, one at a time, and your test must fail with each one. One of the defects always takes a single unit: which amount would hide it? Compare with the [answer](../answers/README.md#your-first-test).

## Summary

A file and a function that start with `test_`, one rule, one `assert` with a result you calculated yourself. That is already a real test.

## Navigation

[Guide](../../../README.md) · [Previous: The Stockroom Project](../the-stockroom-project/README.md) · [Next: Watching a Test Fail](../watching-a-test-fail/README.md)
