# Reviewing Tests

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Review tests for clarity, relevance and the ability to fail

## Prerequisites

[A Risk-Based Test Strategy](../risk-based-strategy/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A new test is reviewed like any other code, but the main question is different. A mistake in the program makes a test fail. A mistake in a test usually makes nothing happen: it stays green.

Ask three questions, in this order:

1. **Can it fail?** Find the `assert` and ask whether it always runs, and with which values. Then break the code or the expectation, and see the test fail.
2. **Is it relevant?** Say which rule it protects and which defect it would find. If you cannot, ask the author.
3. **Is it clear?** Read only the name and the failure message. Do they tell you what stopped working?

The order matters. A better name does not help a test that never checks anything.

A useful comment gives a fact, its consequence and a suggestion. "I do not like this loop" gives none of them.

## Examples

Somebody proposes this test for the list of products to restock. It passes:

```python
# practice/m08/reviewing-tests/example/test_proposed.py
from stockroom.rules import Product, needs_restock
from stockroom.stock import Stock


def test_restock():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    for sku in stock.to_restock():
        assert needs_restock(stock.get(sku))
```

There is an `assert`, but it is inside a loop. To answer the first question, the reviewer changes the expectation to something absurd:

```python
# from practice/m08/reviewing-tests/example/test_nonsense.py
    for sku in stock.to_restock():
        # Nonsense on purpose: this must fail, if it runs.
        assert sku == "banana"
```

## Expected results

```text
$ python -m pytest -q practice/m08/reviewing-tests/example/test_proposed.py
.                                                                        [100%]
1 passed in 0.01s
```

```text
$ python -m pytest -q practice/m08/reviewing-tests/example/test_nonsense.py
.                                                                        [100%]
1 passed in 0.01s
```

The absurd version passes too. The only product has 10 units and a reorder point of 4, so the list is empty and the loop never runs its body. The test cannot fail while `to_restock` returns an empty list, and a defect that loses every product does exactly that.

The comment of the reviewer: "With this product, `to_restock()` returns an empty list, so the `assert` never runs. I changed it to compare with `"banana"` and the test still passed. Could you add a low product and compare the whole list?"

The author agrees, and gives the test the name of the rule:

```python
# from practice/m08/reviewing-tests/example/test_after_review.py
def test_only_the_low_product_is_in_the_restock_list():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
    assert stock.to_restock() == ["MOU-001"]
```

```text
$ python -m pytest -q practice/m08/reviewing-tests/example/test_after_review.py
.                                                                        [100%]
1 passed in 0.01s
```

## Common errors

Approving because the tests are green: they were green for the author too. Discussing names and spaces before asking whether the test can fail. Asking for more tests without saying which defect is missing. Changing the code to make the review test fail and forgetting to undo it.

## Safety

Running the tests of another person means running their code on your computer. Read the change first, above all when it touches files, the network or `conftest.py`.

## Guided activity

Review this file as if it were a proposal from a colleague. All its tests pass:

```python
# practice/m08/reviewing-tests/start/test_pull_request.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import InsufficientStock, Product, needs_restock
from stockroom.stock import Stock


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("KEY-001", "Keyboard", quantity=2, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_received_units_are_added():
    stock = make_stock()
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_all():
    stock = make_stock()
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
        assert stock.get("CAB-001").quantity == 10


def test_to_restock():
    stock = make_stock()
    expected = [p.sku for p in stock.products() if needs_restock(p)]
    assert stock.to_restock() == expected


def test_days_left():
    assert days_left(make_stock().get("CAB-001"), daily_use=4)
```

1. For each test, answer the three questions. One of the four needs no change. Which one?
2. For each of the others, write one comment with a fact, its consequence and a suggestion.
3. Now be the author. Correct the tests until the checker finds all the defects:

```bash
python practice/check.py m08/reviewing-tests
```

Compare with the [answer](../answers/README.md#reviewing-tests).

## Summary

Ask first whether the test can fail, then whether it matters, then whether it is clear. Prove the first answer: break something and look.

## Navigation

[Guide](../../../README.md) · [Previous: A Risk-Based Test Strategy](../risk-based-strategy/README.md) · [Next: The Suite in CI](../suite-in-ci/README.md)
