# Invalid Input and Negative Cases

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Check that invalid input is rejected with the documented error

## Prerequisites

[Decision Tables](../decision-tables/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A negative case gives the code something it must refuse. The expected result is not "it breaks": it is the documented error, with its type and its message.

Three habits make negative cases useful:

- **One invalid thing at a time.** The code stops at the first problem it finds. If the input has two, the second check is never reached, and it can disappear without any test failing.
- **The error comes from the rule.** In Stockroom, a value of the wrong type raises `TypeError`, and a value that breaks the rule raises `ValueError`. If the documentation does not say, decide it and write it down before the test.
- **A valid neighbor.** A function that refuses everything passes every negative test. Keep at least one case that must be accepted.

## Examples

Amounts that `receive` must refuse, all with the same product. The error and the message are parameters of the case too:

```python
# practice/m02/negative-cases/example/test_receive_refuses.py
import pytest

from stockroom.rules import Product, receive

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "error", "message"), [
    pytest.param(0, ValueError, "amount must be at least 1", id="zero"),
    pytest.param(-5, ValueError, "amount must be at least 1", id="negative"),
    pytest.param("5", TypeError, "amount must be a whole number", id="text"),
    pytest.param(None, TypeError, "amount must be a whole number", id="missing"),
    pytest.param(True, TypeError, "amount must be a whole number", id="yes or no"),
])
def test_invalid_amount_is_refused(amount, error, message):
    with pytest.raises(error, match=message):
        receive(CABLE, amount)


def test_the_same_product_accepts_a_valid_amount():
    assert receive(CABLE, 5).quantity == 15
```

Each case has only one problem, and each group of invalid inputs is there. `True` has its own case because Python treats it as the number 1. Without the check, the stock would receive one unit.

## Expected results

```text
$ python -m pytest -q practice/m02/negative-cases/example
......                                                                   [100%]
6 passed in 0.02s
```

Five refusals and one acceptance. Without the message, the test would accept any `ValueError`, even one from another check.

## Common errors

Several invalid values in one call: the test proves only the first check. Expecting `Exception`: a typing mistake in the test also raises an exception, and the test would pass. Running the code to discover which error to expect: that confirms what the code does, not what it should do. Testing only invalid inputs of the wrong type and forgetting those with the right type and an impossible value.

## Safety

Error messages can end up in logs and on screens. A message should help to fix the input without repeating passwords or personal data, and your invalid examples must be invented too.

## Guided activity

This test gives `Product` four invalid values at once, and passes:

```python
# practice/m02/negative-cases/start/test_product.py
import pytest

from stockroom.rules import Product


def test_invalid_product_is_refused():
    with pytest.raises(ValueError):
        Product("cab-001", "   ", quantity=-1, reorder_point=-1)
```

It misses the four planted defects. Why? In `practice/m02/negative-cases/start/test_product.py`, write one case for each problem: a SKU in lowercase, a name with only spaces, a quantity of -1 and a reorder point of -1. In each case, the other three fields must be valid. The messages are in `stockroom/rules.py`; check that each one says what the rule says. Add one test for a valid product and run:

```bash
python practice/check.py m02/negative-cases
```

Compare with the [answer](../answers/README.md#invalid-input-and-negative-cases).

## Summary

A negative case has one problem, one documented error and a valid neighbor. That way, each check in the code has a test that notices when it disappears.

## Navigation

[Guide](../../../README.md) · [Previous: Decision Tables](../decision-tables/README.md) · [Next: State After a Failure](../state-after-failure/README.md)
