# Judging the Health of a Suite

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Judge a suite by the defects it catches, its cost and the trust it earns

## Prerequisites

[Slow Suites](../slow-suites/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

The number of tests does not say whether a suite is good, and neither does the coverage. Ask three questions, and answer each one with something that you ran:

1. **Defects.** Which mistakes does it catch, and which survive? Look at planted defects and at real ones that escaped.
2. **Cost.** How long does it take? How many tests must change when one rule changes?
3. **Trust.** When it is red, is there a defect? When it is green, was the rule in the name of each test really checked? Do the tests pass in any order?

There is no single grade that joins the three. A suite can be fast and catch nothing, or catch everything and be so slow that nobody runs it. The answers should end in a decision: what to strengthen, what to join, what to remove.

## Examples

This suite for `Stock` has five green tests:

```python
# from practice/m07/suite-health/start/test_stock.py
@pytest.fixture
def stock():
    time.sleep(0.05)  # Give the stock time to get ready.
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.mark.parametrize(("amount", "left"), [(2, 8), (3, 7), (4, 6)])
def test_remove_takes_units(stock, amount, left):
    stock.remove("CAB-001", amount)
    assert stock.get("CAB-001").quantity == left


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 1, "MOU-001": 4})


def test_to_restock(stock):
    assert "MOU-001" in stock.to_restock()
```

Measure the time, and then plant the defects:

```bash
python -m pytest -q --durations=3 practice/m07/suite-health/start
python practice/check.py m07/suite-health
```

## Expected results

The output of one run, with times that change on each computer:

```text
.....                                                                    [100%]
============================= slowest 3 durations ==============================
0.05s setup    practice/m07/suite-health/start/test_stock.py::test_remove_takes_units[2-8]
0.05s setup    practice/m07/suite-health/start/test_stock.py::test_remove_takes_units[3-7]
0.05s setup    practice/m07/suite-health/start/test_stock.py::test_remove_takes_units[4-6]
5 passed in 0.27s
```

```text
$ python practice/check.py m07/suite-health
Tests that pass on the correct code: 5
caught  remove-ignores-amount: remove always takes one unit
MISSED  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
MISSED  restock-always: every product needs restock
Planted defects caught: 1 of 3
```

The three answers, with the evidence:

| Question | Evidence | Reading |
|---|---|---|
| Defects | 1 of 3 caught | Two rules can break without a warning |
| Cost | `setup` takes 0.05 s in every test | The fixture sleeps for nothing: a `Stock` is ready when it is created |
| Trust | `test_refused_order_changes_nothing` passes when the order changes the stock | The name promises more than the test checks |

The number five also misleads. Three of the tests are the same case with other amounts, so they catch the same defects.

## Common errors

Answering by opinion: "the suite is good" needs a command and its result. Adding tests to raise a number. Judging the person who wrote it, and not the suite: this one may have been right for an older rule. Trying to repair everything at once: start with the defect that would cost the most.

## Safety

Before you remove a test that looks useless, find out which defect it was written for, in its name or in the history of the project. Remove it only after the others are shown to catch that defect.

## Guided activity

Improve the suite in `practice/m07/suite-health/start` until each of the three answers is better. Decide what to do with:

1. the pause in the fixture;
2. the three cases of `test_remove_takes_units`;
3. the test whose name promises too much;
4. `test_to_restock`, which also passes if every product needs restock.

```bash
python practice/check.py m07/suite-health
```

The checker also runs this suite in reverse order. At the end, fill in the table again with your new evidence, and write one sentence for a colleague: can this suite be trusted, and for what? Compare with the [answer](../answers/README.md#judging-the-health-of-a-suite).

## Summary

Defects caught, cost and trust, each one with evidence, and then a decision. The next module uses these answers to change code and tests with less risk.

## Navigation

[Guide](../../../README.md) · [Previous: Slow Suites](../slow-suites/README.md)
