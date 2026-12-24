# Flaky Suite Rescue: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

These are the causes. The order is the one in which they usually appear:

| Cause | Where | Evidence | How to make it appear every time |
|---|---|---|---|
| Shared state that a test needs | `HISTORY`: the second alert is empty only because another test recorded the first | It fails alone, always with the same two SKUs | Run it alone |
| Shared state that a test dirties | `STOCK` and `MESSAGES`: the delivery of the mouse changes what the message has | The message test fails when it runs before the delivery | Run it alone |
| Order of a set | `skus_sent` joins the elements of a set | The same two SKUs, sometimes in the other order | Fix `PYTHONHASHSEED`, or let the checker do it |
| Chance | `test_a_reference_has_the_date_and_a_number` expects 0791, the fourth number after the seed of another test | Alone, the number is another one in almost every run | Run it alone |
| Clock | `date.today()` is read more than once in the same check | None in a normal run. You find it by reading | Give two different dates, as at midnight |

The order of the set was hidden by the shared state. While the delivery ran first, only one SKU was low, and a set with one element has only one order. With a new stock for each test there are two SKUs, and the second cause appears.

```python
# practice/m09/flaky-suite-rescue/solution/test_alerts.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock

FRIDAY = date(2027, 1, 15)


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.fixture
def history():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteHistory(connection)


@pytest.fixture
def messages():
    return []


@pytest.fixture
def send(messages):
    def send(subject, text):
        messages.append(text)
    return send


def broken_send(subject, text):
    raise ConnectionRefusedError("server is down")


def test_a_delivery_takes_the_mouse_off_the_list(stock):
    stock.receive("MOU-001", 5)
    assert stock.to_restock() == ["KEY-001"]


def test_a_failed_alert_is_not_in_the_history(stock, history):
    notify(stock, broken_send, history, FRIDAY)
    assert not history.was_sent("KEY-001", FRIDAY)


def test_the_message_has_the_low_products(stock, history, messages, send):
    notify(stock, send, history, FRIDAY)
    assert messages == ["KEY-001\nMOU-001"]


def test_the_second_alert_of_the_day_sends_nothing(stock, history, messages, send):
    notify(stock, send, history, FRIDAY)
    messages.clear()
    assert notify(stock, send, history, FRIDAY) == []
    assert messages == []
```

```python
# practice/m09/flaky-suite-rescue/solution/test_references.py
import random
from datetime import date

from stockroom.references import new_reference


def fifth_of_january():
    return date(2027, 1, 5)


class SmallNumber:
    """Chance under control: the choice is always the same small number."""

    def randrange(self, stop):
        return 42


def test_the_same_seed_gives_the_same_reference():
    first = new_reference(fifth_of_january, random.Random(7))
    assert new_reference(fifth_of_january, random.Random(7)) == first


def test_a_reference_has_the_date_and_four_digits():
    assert new_reference(fifth_of_january, SmallNumber()) == "ORD-20270105-0042"
```

`test_two_references_are_different` was removed. `new_reference` does not promise different references: it chooses one number among 10,000, so two of them can be equal, and the test would fail about once in 10,000 runs. If the shop needs unique references, this is a missing rule in the code, and the team must know about it. A test that almost always passes does not guarantee it.

## Expected result

```text
$ python practice/check.py m09/flaky-suite-rescue --solution
Tests that pass on the correct code: 6
caught  alert-repeats: the same product is sent again on the same day
caught  alert-recorded-before-sending: an alert that failed is recorded as sent
caught  reference-drops-zeros: a small number loses its zeros on the left
caught  m04-reference-swaps-day-and-month: the reference has the day before the month
Planted defects caught: 4 of 4
This does not prove that the suite is complete.
```

There are six tests, one fewer than before, and the four defects are still caught.

## Decisions

**A fixture for each object, and no cleaning between tests.** Emptying `MESSAGES` at the start of each test would work today. The next person to write a test would have to remember it. With fixtures, a new test starts clean without anybody remembering anything.

**The message is compared with the exact text.** The function `skus_sent` disappeared together with its set. `sorted` would also remove the instability. But the message of `notify` has a defined order, the one of the SKUs, so the test can check that too.

**The small number is a decision.** A generator with the seed 7 is also repeatable, but its first number is 5305, which already has four digits. The suite would be stable and would stop noticing a reference that loses its zeros. The start suite noticed it by luck, with 0791. `SmallNumber` returns 42 and says why it exists.

**The date is also a decision.** 5 January has a different day and month. On 1 January, a reference with the two in the wrong places would look right. With the real date, the protection of the suite would vanish on twelve days of each year.

**The test of the seed stayed, with a generator of its own.** `random.seed(7)` changes the generator that the whole process shares, and this is how one test decided the result of another. `random.Random(7)` belongs to one test.

**Rejected: larger limits, retries and a fixed order.** They change the color and keep the cause. A fixed order would also hide the next dependence.

## Extensions

1. For example: "The plugin would make the red go away and leave the causes. Four of our five causes depend on another test or on the date, so the same failure would come back at another moment. Worse, a real defect that appears only sometimes would also become green. I suggest that a flaky test receives an owner and a date, and stays apart from the others until then. We corrected these five causes in one afternoon."
2. In the same order, none of them. The shared state gives the same result in every run, it hides the order of the set, the seed of the first test fixes the chance, and ten runs in a few minutes do not reach midnight. You need another order, each test alone, other values of `PYTHONHASHSEED` and, for the clock, reading the code.
3. A possible checklist: Does the test pass alone? Does it change anything at the top of the file, or in the process, that stays for the next one? Where do the date and the random numbers come from? Does it compare text that was built from a set? If the rule breaks, will this value show it?

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
