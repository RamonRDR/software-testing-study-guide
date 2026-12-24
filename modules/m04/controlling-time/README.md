# Controlling Time and Randomness

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Make code that depends on the clock or on chance repeatable

## Prerequisites

[Where to Patch and autospec](../where-to-patch/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Code that uses the clock or chance gives a different result on each run. The test then has two poor options: to check almost nothing, or to repeat the calculation of the code.

The way out is to choose the date and the number. `new_reference` lets you do that, because it receives both as parameters:

```python
# from stockroom/references.py
def new_reference(clock=date.today, rng=random):
    """Return a reference such as ORD-20270115-0427."""
    return f"ORD-{clock():%Y%m%d}-{rng.randrange(10_000):04}"
```

In normal use, `clock` is `date.today` and `rng` is the module `random`. In a test, `clock` can be any function that returns a date, and `rng` any object with the method `randrange`.

`daily_alert` calls `date.today()` itself, so there you replace the name `date` in the module that uses it. It is not possible to replace only `date.today`: Python does not allow changes to that type.

## Examples

The first test passes both dependencies. In the second, `clock` is a mock whose `today` always returns the same day:

```python
# from practice/m04/controlling-time/example/test_time.py
class FixedChoice:
    def __init__(self, number):
        self.number = number

    def randrange(self, stop):
        return self.number


def test_reference_joins_the_day_and_the_number():
    reference = new_reference(lambda: date(2026, 1, 1), FixedChoice(4271))
    assert reference == "ORD-20260101-4271"


def test_the_alert_is_recorded_on_the_day_of_the_clock(monkeypatch):
    clock = Mock()
    clock.today.return_value = date(2026, 1, 15)
    monkeypatch.setattr(alerts, "date", clock)
    monkeypatch.setattr(alerts, "send_mail", Mock())
    history = Mock()
    history.was_sent.return_value = False
    mouse = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
    alerts.daily_alert(Stock([mouse]), history)
    history.record.assert_called_once_with("MOU-001", date(2026, 1, 15))
```

```bash
python -m pytest -q practice/m04/controlling-time/example
```

## Expected results

```text
$ python -m pytest -q practice/m04/controlling-time/example
..                                                                       [100%]
2 passed in 0.01s
```

Both tests give the same result today, at midnight or in five years. The expected values are written in full, so you can check them by reading.

## Common errors

Calling `date.today()` in the test and again in the code: if midnight passes between the two, they differ. Building the expected value with the formula of the code: a mistake in the formula appears on both sides. Relying only on `random.Random(7)`, a generator that starts from a chosen number: it repeats its results, but whoever reads the test cannot tell why the number is 5305. Waiting with `time.sleep`: the suite becomes slow and the result still depends on the computer.

## Safety

A number from `random` can be guessed. It is fine for an order reference, but not for a password or an access code. For those, Python has the module `secrets`.

## Guided activity

This test accepts any date and any four digits:

```python
# practice/m04/controlling-time/start/test_reference.py
import re

from stockroom.references import new_reference


def test_reference_has_a_date_and_four_digits():
    assert re.fullmatch(r"ORD-\d{8}-\d{4}", new_reference())
```

Run the checker a few times:

```bash
python practice/check.py m04/controlling-time
```

`reference-drops-zeros` only shows itself when the number has fewer than four digits, which happens about once in ten runs. The other defect puts the day before the month, and this test can never see it.

Write a test with a fixed date and number, using the class `FixedChoice` of the example. Choose the values with care: would January 1 and 4271, as in the example, find both defects? Finish when the checker finds both every time, and compare with the [answer](../answers/README.md#controlling-time-and-randomness).

## Summary

Take control of the date and of the number, preferably through parameters. Then choose the values that show the defect, instead of waiting for them to appear by chance.

## Navigation

[Guide](../../../README.md) · [Previous: Where to Patch and autospec](../where-to-patch/README.md) · [Next: When There Are Too Many Mocks](../too-many-mocks/README.md)
