# Testing Legacy Code

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Record current behavior with characterization tests before changing untested code

## Prerequisites

[Refactoring with Tests](../refactoring-with-tests/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Legacy code is code that people use and that has no tests to protect it. Often nobody remembers why it does what it does. To change it safely you need tests, but there is no written rule to take the expected result from.

In this situation, ask the code. A characterization test records what the code does today, right or wrong:

1. Call the code with an input that interests you, and compare the result with something that is clearly wrong, such as `"?"`.
2. Run the test. The failure shows the real result.
3. Copy that result to the test, and give the test a name that describes what you saw.

This is the opposite of the usual advice, to take the expected result from the rule. The aim is different too. The test does not say that the result is right. It tells you when a change alters it.

Choose the inputs by reading the code. Each `if` and each parameter is a question.

## Examples

In the last lesson, we protected only the marks of the shelf labels before changing `label`. What does it do with a name of more than 20 characters? Ask:

```python
# practice/m08/legacy-code/example/test_1_question.py
from stockroom.labels import label
from stockroom.rules import Product


def test_what_happens_to_a_long_name():
    keyboard = Product("KEY-001", "Mechanical keyboard full size", quantity=10, reorder_point=2)
    assert label(keyboard) == "?"
```

After reading the answer, the test becomes a record:

```python
# from practice/m08/legacy-code/example/test_2_record.py
def test_a_long_name_is_cut_and_ends_with_a_period():
    keyboard = Product("KEY-001", "Mechanical keyboard full size", quantity=10, reorder_point=2)
    assert label(keyboard) == "001 MECHANICAL KEYBOARD."
```

## Expected results

```text
$ python -m pytest -q --tb=short practice/m08/legacy-code/example/test_1_question.py
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________ test_what_happens_to_a_long_name _______________________
practice/m08/legacy-code/example/test_1_question.py:8: in test_what_happens_to_a_long_name
    assert label(keyboard) == "?"
E   AssertionError: assert '001 MECHANICAL KEYBOARD.' == '?'
E     
E     - ?
E     + 001 MECHANICAL KEYBOARD.
=========================== short test summary info ============================
FAILED practice/m08/legacy-code/example/test_1_question.py::test_what_happens_to_a_long_name
1 failed in 0.02s
```

The product is a "Mechanical keyboard full size", and the label says `MECHANICAL KEYBOARD.`, with a period at the end. The name was cut, but it looks complete. Is it a defect? You do not know yet. Somebody may have a printer that only takes 20 characters. Record it, ask the people who use the labels, and change it later if they agree.

```text
$ python -m pytest -q practice/m08/legacy-code/example/test_2_record.py
.                                                                        [100%]
1 passed in 0.01s
```

If somebody changes the cut without noticing, this test fails and shows the old and the new text.

## Common errors

Correcting an odd result at the same time as you record it: then no test shows what changed for the people who use it. Writing the result that you think is right, instead of the real one. Recording hundreds of outputs without looking at them: nobody will know which ones matter. Calling the test `test_label_3`: the name must say what the code does.

## Safety

Before you call unknown code, read it and look for what it touches: files, a database, messages. Replace those parts or use a temporary folder. A question to the code must not send a real e-mail.

## Guided activity

Record the behavior of `label` before somebody changes it. This suite has only one test:

```python
# practice/m08/legacy-code/start/test_label_today.py
from stockroom.labels import label
from stockroom.rules import Product


def product(name="USB cable", quantity=10):
    return Product("CAB-001", name, quantity=quantity, reorder_point=4)


def test_shelf_label():
    assert label(product()) == "001 USB CABLE"
```

```bash
python practice/check.py m08/legacy-code
```

Ask the code about these points, one by one, and turn each answer into a test:

1. A name with exactly as many characters as the width `w`. You can choose a small `w` instead of a long name.
2. A box label, with `f=1`. Does it show that the product is low?
3. Spaces before and after the name.

The project has its own tests in `tests/test_labels.py`. Do not open them yet. When your tests catch every defect of the checker, compare them with those of the project: what do those record that yours do not? Then see the [answer](../answers/README.md#testing-legacy-code).

## Summary

When there is no written rule, ask the code and record the answer. First protect what it does today, then decide what must change.

## Navigation

[Guide](../../../README.md) · [Previous: Refactoring with Tests](../refactoring-with-tests/README.md) · [Next: A Risk-Based Test Strategy](../risk-based-strategy/README.md)
