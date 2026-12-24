# Flaky Tests

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Identify the cause of an intermittent failure instead of rerunning until it passes

## Prerequisites

[Checking a Suite with Planted Defects](../planted-defects/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A flaky test passes and fails with the same code. Running it again until it passes removes the red color and keeps the cause. The cause may be in the test, but it may also be a real defect that appears only sometimes.

Something changes between the runs. These are the usual suspects, and the evidence that points to each one:

| Cause | Evidence |
|---|---|
| Clock | It fails at certain hours or days, and the message shows dates |
| Chance | The values in the message change with each failure |
| Order of a set | The same items appear in another order |
| Shared state | It passes alone and fails with others. The next lesson covers this |
| Short timeout | It fails when the computer is busy, and the message mentions a time limit |

To confirm a suspect, control it. If the failure then appears every time, or for the same values every time, you found the cause.

## Examples

`pick_to_count` chooses two products for someone to count today:

```python
# practice/m07/flaky-tests/example/test_pick.py
import random

SKUS = ["CAB-001", "HUB-001", "KEY-001", "MOU-001", "PEN-001"]


def pick_to_count(skus, rng=random):
    """Choose two different products to count today."""
    return [rng.choice(skus), rng.choice(skus)]


def test_the_two_products_are_different():
    first, second = pick_to_count(SKUS)
    assert first != second
```

This test fails about once in five runs, and running it again almost always helps. The message shows two equal products, and which ones changes, so the suspect is chance. A seed is the number from which `random` starts: the same seed always gives the same choices. This test uses eight fixed seeds, in place of one unknown choice:

```python
# from practice/m07/flaky-tests/example/test_pick_seeds.py
@pytest.mark.parametrize("seed", range(8))
def test_the_two_products_are_different(seed):
    first, second = pick_to_count(SKUS, random.Random(seed))
    assert first != second
```

```bash
python -m pytest -q --tb=short practice/m07/flaky-tests/example/test_pick_seeds.py
```

## Expected results

```text
$ python -m pytest -q --tb=short practice/m07/flaky-tests/example/test_pick_seeds.py
F.F.....                                                                 [100%]
=================================== FAILURES ===================================
____________________ test_the_two_products_are_different[0] ____________________
practice/m07/flaky-tests/example/test_pick_seeds.py:17: in test_the_two_products_are_different
    assert first != second
E   AssertionError: assert 'MOU-001' != 'MOU-001'
____________________ test_the_two_products_are_different[2] ____________________
practice/m07/flaky-tests/example/test_pick_seeds.py:17: in test_the_two_products_are_different
    assert first != second
E   AssertionError: assert 'CAB-001' != 'CAB-001'
=========================== short test summary info ============================
FAILED practice/m07/flaky-tests/example/test_pick_seeds.py::test_the_two_products_are_different[0]
FAILED practice/m07/flaky-tests/example/test_pick_seeds.py::test_the_two_products_are_different[2]
2 failed, 6 passed in 0.02s
```

Now the failure repeats. Seeds 0 and 2 fail in every run, on every computer, and the message explains why: each `rng.choice` chooses from all the products, so the second choice can repeat the first. The test was right. The defect is in the code, and it would send a person to count the same product twice.

`sample` chooses without repeating:

```python
# from practice/m07/flaky-tests/example/test_pick_fixed.py
def pick_to_count(skus, rng=random):
    """Choose two different products to count today."""
    return rng.sample(skus, 2)
```

```text
$ python -m pytest -q practice/m07/flaky-tests/example/test_pick_fixed.py
........                                                                 [100%]
8 passed in 0.02s
```

The seeds that failed before are still in the test, so this green has a meaning.

## Common errors

Adding a loop or a plugin that tries again: the defect stays and now nobody sees it. Choosing one seed that passes and keeping only that one: the test becomes stable by hiding the failure. Blaming the test before reading the message. Making a timeout longer without finding out what was slow. Concluding that it is corrected because it passed three times: a test that fails once in five runs passes three times in about half of the attempts.

## Safety

While you look for the cause, you may need to separate the test so that it does not block other people. Write down who will look at it and until when. A flaky test set aside with no date is a deleted test.

## Guided activity

This test is flaky:

```python
# practice/m07/flaky-tests/start/test_sku_list.py
def sku_list(skus):
    """Return each SKU once, for the text of a message."""
    return ", ".join(set(skus))


def test_a_repeated_sku_appears_once():
    skus = ["MOU-001", "CAB-001", "MOU-001"]
    assert sku_list(skus) == "CAB-001, MOU-001"
```

Run it until you have seen it pass and fail, which rarely takes more than ten runs:

```bash
python -m pytest -q --tb=short practice/m07/flaky-tests/start
```

1. Which cause in the table fits the message? What is the evidence?
2. Make it fail every time, with a temporary change that controls the suspect.
3. Correct the cause. Is it in the test or in the function?

Then name the cause of two other reports and say what you would do to confirm it:

- A. A test compares two dates. It failed once, in a run that began at 23:59, and the message shows two days in a row.
- B. A test starts a process with a limit of 0.2 seconds. It fails with `TimeoutExpired`, only while the computer runs another heavy task.

Compare with the [answer](../answers/README.md#flaky-tests).

## Summary

Read what changes in the message, choose a suspect and control it until the failure repeats. Then correct the cause, in the test or in the code, and never the color.

## Navigation

[Guide](../../../README.md) · [Previous: Checking a Suite with Planted Defects](../planted-defects/README.md) · [Next: Order-Dependent Tests](../order-dependence/README.md)
