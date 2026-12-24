# Mid-level Mock Interview: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Other answers can be as good. Use the rubric to judge what yours has.

## Stage 1: Opening (5 minutes)

A shop said that some restock alerts did not arrive. We could not repeat it, so I compared the days with and without alerts. On the bad days, the log had an error of the mail server in the morning. That gave me the missing input: a delivery that fails. I wrote a test with a `send` that raises `OSError` and a second call on the same day. It failed, because the code recorded the alert before it was sent, and the second call found it as already sent. The correction moved one line. The test stayed, with the name of the rule: an alert that failed is tried again. I learned to ask first what was different on the bad day.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Describes the way to the cause, with evidence and not luck
- Shows how the failure was made to repeat
- Leaves a regression test and says which rule it protects
- Separates what was known from what was supposed

## Stage 2: Concepts (8 minutes)

One: `os.environ` belongs to the whole process. If my test writes to it and nobody undoes it, the next test sees my value and may fail or pass for the wrong reason. `monkeypatch` puts the old value back at the end, even when the test fails.

Two: from a mock that accepts anything. A plain `Mock` would accept `send_mail("ana@example.com")` without the subject and the text, and the test would pass while the program fails. With `autospec=True`, that call raises `TypeError`, as the real function would.

Three: I read the traceback first, because it often names the line and the value. I open `pdb` when the final values are wrong and I do not see how the code arrived there, for example in a loop. Before I print a value, I say what I expect.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Explains the effect on other tests, also after a failure
- Explains that a plain mock accepts calls that the real function refuses
- Uses the traceback and the debugger for different needs
- Gives an example in at least two of the answers

## Stage 3: Reading a test that fails (10 minutes)

The patch is in the wrong place. `alerts.py` has its own name for the function, `stockroom.alerts.send_mail`, and that name still points to the real one. To define the variable `STOCKROOM_MAIL_HOST` would be a dangerous correction: the test could send a real message.

There are more problems. The file `alerts.db` stays in the folder, so after a good run, the second one on the same day would send nothing. The connection is never closed. The buyer depends on the computer where the test runs. And `send_mail.called` accepts any recipient and any text.

```python
import sqlite3
from contextlib import closing
from unittest.mock import patch

from stockroom.alerts import daily_alert
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock

MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def test_the_buyer_receives_the_products_to_restock(monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")

    with closing(sqlite3.connect(":memory:")) as connection:
        with patch("stockroom.alerts.send_mail", autospec=True) as send_mail:
            daily_alert(Stock([MOUSE]), SqliteHistory(connection))

    send_mail.assert_called_once_with("ana@example.com", "Products to restock: 1", "MOU-001")
```

The date still comes from the clock, but it does not change this result, because the database is empty and the function runs only once.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Explains why the real function was called
- Finds the shared file and what it causes in a second run
- Notices the environment variable or the weak check
- Writes a test that checks recipient, subject and text without a real server

## Stage 4: Writing tests on paper (14 minutes)

My cases, with a reorder point of 4: from 10 to 4 warns, because the point itself is low. From 6 to 5 does not warn. From 4 to 3 does not warn either, because the product was already low. A refusal warns nobody and changes nothing. A warning that fails returns `False`, and the units still leave. The stock is the real one, because it is fast. Only `send` needs a double: the method `append` of a list, or a function that raises `OSError`.

```python
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


def cables(quantity):
    return Stock([Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)])


def broken_send(sku):
    raise OSError("server is down")


def test_the_removal_that_reaches_the_reorder_point_warns_once():
    stock, warned = cables(10), []
    assert remove_and_warn(stock, "CAB-001", 6, warned.append) is True
    assert warned == ["CAB-001"]
    assert stock.get("CAB-001").quantity == 4


@pytest.mark.parametrize("quantity", [
    pytest.param(6, id="still above the point"),
    pytest.param(4, id="already low"),
])
def test_other_removals_warn_nobody(quantity):
    stock, warned = cables(quantity), []
    assert remove_and_warn(stock, "CAB-001", 1, warned.append) is False
    assert warned == []
    assert stock.get("CAB-001").quantity == quantity - 1


def test_a_refused_removal_warns_nobody_and_changes_nothing():
    stock, warned = cables(10), []
    with pytest.raises(InsufficientStock):
        remove_and_warn(stock, "CAB-001", 11, warned.append)
    assert warned == []
    assert stock.get("CAB-001").quantity == 10


def test_the_units_leave_even_if_the_warning_fails():
    stock = cables(10)
    assert remove_and_warn(stock, "CAB-001", 6, broken_send) is False
    assert stock.get("CAB-001").quantity == 4
```

The case of the product that was already low is the easiest to forget. Without it, a function that warns at each removal would pass.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Covers the three starting points: becomes low, stays above, was already low
- Tests the refusal, with no warning and no change
- Tests the failed delivery, and checks the units and the returned value
- Uses the real stock, and a double only for `send`

## Stage 5: A situation at work (5 minutes)

I would offer help before I argue: "Show me how you checked it by hand." Those steps already are the test, with an input and an expected result, so we can write it together in ten minutes. We run it on the old code, to see that it fails for the reason in the report, and then on the new line. If the client really loses money each minute, I accept that the correction goes first. But then the task for the test exists before we deliver, with a name and Monday as the date, and we look at the program after the delivery. A correction in one line can come back in one line, when somebody simplifies it. The test is what tells that person why the line is there.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Helps the colleague instead of only refusing
- Wants to see the test fail on the old code
- Weighs the urgency, and leaves no promise without a name and a date

## Stage 6: Your questions (3 minutes)

How long do you wait for the result of the suite after a change, and what do you do while you wait? How do you test the parts that depend on other companies, such as payment or mail? And tell me about the last defect that reached a user: what did you change afterwards? The third answer interests me most, because it shows whether the team looks for the cause or for a person to blame.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Asks about time, dependencies or escaped defects, and not about tool names
- Explains why the answer matters
- Uses the time for two or three questions, with room for the answers

**Lesson:** [Replacing Values with monkeypatch](../../../../modules/m04/monkeypatch/README.md), [Where to Patch and autospec](../../../../modules/m04/where-to-patch/README.md), [When There Are Too Many Mocks](../../../../modules/m04/too-many-mocks/README.md), [An Isolated SQLite Database](../../../../modules/m05/sqlite-isolation/README.md), [Debugging with pdb](../../../../modules/m06/debugging-with-pdb/README.md), [Regression Tests](../../../../modules/m06/regression-tests/README.md)

## Navigation

[Guide](../../../../README.md) · [Back to the questions](../README.md)
