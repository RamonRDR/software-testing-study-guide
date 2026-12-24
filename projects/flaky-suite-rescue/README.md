# Flaky Suite Rescue

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Make an unstable suite repeatable in any order and explain each cause

## Level

Senior. Reserve two to three hours.

## Prerequisites

[Flaky Tests](../../modules/m07/flaky-tests/README.md) and [Order-Dependent Tests](../../modules/m07/order-dependence/README.md). You also use [Isolation and Test Order](../../modules/m03/isolation-and-order/README.md), [Controlling Time and Randomness](../../modules/m04/controlling-time/README.md) and [Checking a Suite with Planted Defects](../../modules/m07/planted-defects/README.md). Have the environment active and the terminal in the `stockroom` folder.

## Scenario

In a fictional team, the suite of the alerts and the references is always green when someone runs it on their computer. The automatic runs change the order of the tests every day. There it fails often, and not always in the same tests, so people start it again until it passes. Last week a real defect waited two days, because everybody thought that the red was the usual one.

You have to give the team a suite that can be trusted again. The team also asks for a written explanation, because it wants to stop writing tests like these. "It is flaky" is not an explanation: for each cause, people need to know what changed between the runs and how you confirmed it.

These are the two files:

```python
# practice/m09/flaky-suite-rescue/start/test_alerts.py
import sqlite3
from datetime import date

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock

STOCK = Stock([
    Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
])
HISTORY = SqliteHistory(sqlite3.connect(":memory:"))
MESSAGES = []


def send(subject, text):
    MESSAGES.append(text)


def broken_send(subject, text):
    raise ConnectionRefusedError("server is down")


def skus_sent():
    """Return each SKU of the messages once, for the comparison."""
    return ", ".join({sku for text in MESSAGES for sku in text.splitlines()})


def test_a_delivery_takes_the_mouse_off_the_list():
    STOCK.receive("MOU-001", 5)
    assert STOCK.to_restock() == ["KEY-001"]


def test_a_failed_alert_is_not_in_the_history():
    notify(STOCK, broken_send, HISTORY, date.today())
    assert not HISTORY.was_sent("KEY-001", date.today())


def test_the_message_has_the_low_products():
    notify(STOCK, send, HISTORY, date.today())
    assert skus_sent() == "KEY-001"


def test_the_second_alert_of_the_day_sends_nothing():
    assert notify(STOCK, send, HISTORY, date.today()) == []
```

```python
# practice/m09/flaky-suite-rescue/start/test_references.py
import random
from datetime import date

from stockroom.references import new_reference


def test_the_same_seed_gives_the_same_reference():
    random.seed(7)
    first = new_reference()
    random.seed(7)
    assert new_reference() == first


def test_two_references_are_different():
    assert new_reference() != new_reference()


def test_a_reference_has_the_date_and_a_number():
    assert new_reference() == f"ORD-{date.today():%Y%m%d}-0791"
```

## Requirements

1. Find every cause of instability in the two files. Some of them may not fail in any of your runs, and correcting one may uncover another.
2. For each cause, write four things in your notes: the cause, the evidence, how you made it appear every time, and the correction.
3. Correct the causes in the tests. The modules of Stockroom are right, so do not change them.
4. No test reads the real date or depends on an unknown random choice.
5. Every test passes alone, in the order of the files and in the reverse order, for any order of the sets.
6. The rescue does not lose protection. The suite still notices an alert that repeats on the same day, a failed alert that is recorded as sent, a reference with fewer than four digits and a reference with the day and the month in the wrong places.
7. If you remove a test, write the reason. To retry, to skip and to fix the order of the tests are not corrections.

## Getting started

The files are in `practice/m09/flaky-suite-rescue/start`. First see the problem: the suite passes.

```bash
python -m pytest -q practice/m09/flaky-suite-rescue/start
```

Now run only the last test of the alerts:

```text
$ python -m pytest -q --tb=short practice/m09/flaky-suite-rescue/start/test_alerts.py::test_the_second_alert_of_the_day_sends_nothing
F                                                                        [100%]
=================================== FAILURES ===================================
________________ test_the_second_alert_of_the_day_sends_nothing ________________
practice/m09/flaky-suite-rescue/start/test_alerts.py:48: in test_the_second_alert_of_the_day_sends_nothing
    assert notify(STOCK, send, HISTORY, date.today()) == []
E   AssertionError: assert ['KEY-001', 'MOU-001'] == []
E     
E     Left contains 2 more items, first extra item: 'KEY-001'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED practice/m09/flaky-suite-rescue/start/test_alerts.py::test_the_second_alert_of_the_day_sends_nothing
1 failed in 0.02s
```

It fails every time, so this is already a reliable reproduction. Which test helped it when the whole file ran?

Do the same with each of the seven tests and write down the result. A test that passes alone is not innocent: it may leave something for the others, or fail only on some days. Then read the code of each test and ask where every value comes from. If it comes from the clock, from chance, from a set or from another test, it is a suspect.

Correct one cause at a time and run everything again before the next one. If a test begins to fail after a correction, read the message before you undo it.

## Check your work

```bash
python practice/check.py m09/flaky-suite-rescue
```

The checker runs the suite in the order of the files and then from the last test to the first. With the files as they are, it stops there and says `some tests fail or are skipped in reverse order`. When this is corrected, it plants four defects, and then runs the suite with three values of `PYTHONHASHSEED`, the variable that decides the order of the texts in a set. If the last step fails, the message is `the suite passes in some runs and fails in others`.

The checker cannot see everything. A test that reads the clock passes today and will fail at midnight, or on a certain day of the year. Look for `today` and `random` in your files and explain each one that is left. Then compare with the [solution](solution/README.md).

## Rubric

| Criterion | Not yet | Good | Very good |
|---|---|---|---|
| Diagnosis | "It is flaky", without a cause | Each cause has evidence from a run | Each cause was made to fail every time before the correction |
| Shared state | Each test cleans what the previous one left | Each test receives its own data from fixtures | You can say, for each shared object, which test changed it and which one depended on it |
| Clock and chance | The value is only read earlier, or the seed is only moved | Date and random choice come from the test | The chosen values can reveal a defect, and you can say which one |
| Protection | A test became weaker to be stable | The planted defects are still caught | Every removed or changed check has a written reason |
| Explanation | It lists changes in the code | It links cause, evidence and correction | A colleague could find the same cause in another suite with it |

## Extensions

1. Someone suggests a plugin that repeats each failed test up to three times. Write the answer that you would give to the team, in at most five sentences.
2. Which of the causes would you find with ten runs in the same order? Which ones would you not find, and what would you do for them?
3. Write a short checklist, with four or five questions, for the review of new tests in this team.

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
