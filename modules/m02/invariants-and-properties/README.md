# Invariants and Property Thinking

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

State a property that holds for every valid input and check it over many cases

## Prerequisites

[State After a Failure](../state-after-failure/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

So far, each case had its own expected result. There is another way: state something that is true for every valid input, and check it over many of them. That statement is a property. When it says that something does not change, it is also called an invariant.

Three questions help to find one:

- **What is preserved?** Taking units from several products lowers the total by exactly those units.
- **What undoes it?** Receiving units and then removing the same units gives back the same product.
- **What can never happen?** The quantity is never below zero.

A property does not need a list of results, so a loop can try hundreds of inputs, including ones that you would not have chosen.

## Examples

The total of the stock after `remove_all`, for every valid pair of amounts from 10 cables and 3 mice:

```python
# practice/m02/invariants-and-properties/example/test_total.py
from stockroom.rules import Product
from stockroom.stock import Stock


def total(stock):
    return sum(product.quantity for product in stock.products())


def test_remove_all_lowers_the_total_by_the_units_taken():
    for cables in range(1, 11):
        for mice in range(1, 4):
            stock = Stock([
                Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
                Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
            ])
            stock.remove_all({"CAB-001": cables, "MOU-001": mice})
            assert total(stock) == 13 - (cables + mice), f"{cables} cables, {mice} mice"
```

The loops try 10 × 3 = 30 pairs, always the same ones, so a failure can be repeated. The lesson "Parametrized Tests" advised against a loop because it stops at the first failure. Here all the inputs check the same statement, and the first pair that breaks it is enough. The text after the comma in the `assert` appears when it fails and says which pair it was.

There are tools that choose the inputs for you. Hypothesis is one of them; it is optional and is not installed in this guide.

## Expected results

```text
$ python -m pytest -q practice/m02/invariants-and-properties/example
.                                                                        [100%]
1 passed in 0.01s
```

One test, 30 cases. But a property is weaker than an example in one way: some wrong answers also satisfy it. If the code mixed up the two products when saving, with the cables left stored as mice and the mice left stored as cables, the total would still be right. That is why properties are added to the examples and do not replace them.

## Common errors

Repeating the calculation of the code inside the test: the same mistake is then on both sides. A loop with no values, such as `range(1, 1)`: nothing is checked, and the test passes. Random inputs without a fixed seed, the number from which the generator starts: the failure disappears on the next run. Including inputs that the rule refuses: a property is about the valid ones.

## Safety

Many cases take time. Keep the ranges small enough for the suite to stay fast, and never run a loop like this against a real service.

## Guided activity

The round trip: receiving units and then removing the same units gives back the same product. The start folder checks it with a single input:

```python
# practice/m02/invariants-and-properties/start/test_round_trip.py
from stockroom.rules import Product, receive, remove


def test_receive_then_remove_gives_the_same_product():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(receive(cable, 1), 1) == cable
```

It misses the three planted defects. In `practice/m02/invariants-and-properties/start/test_round_trip.py`, check the property for many quantities and amounts. Before you choose the ranges, answer: what is the smallest valid quantity? And the smallest valid amount? Then run:

```bash
python practice/check.py m02/invariants-and-properties
```

One of the defects appears with only one quantity. Which one? And which defect could the round trip never see, however many cases you try? Compare with the [answer](../answers/README.md#invariants-and-property-thinking).

## Summary

A property says what is true for every valid input. Check it over many fixed cases, starting from the smallest ones, and keep some examples with exact results beside it.

## Navigation

[Guide](../../../README.md) · [Previous: State After a Failure](../state-after-failure/README.md)
