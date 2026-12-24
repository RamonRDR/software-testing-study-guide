# Fast and Reliable Integration Tests

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Separate slow tests and remove dependence on network, clock and shared state

## Prerequisites

[Contracts Between Layers](../contract-between-layers/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

People stop running a suite that takes long, and stop believing one that fails for no reason. Integration tests risk both, because they touch things outside the code. A reliable test controls everything that can change its result:

- Network: another computer may be slow or unavailable. Pass in a function that takes the place of the real call.
- Clock: the date is different each day. Pass in a fixed date.
- Shared state: data left by another test. Give each test its own file or database.

The clock can deceive even in a short test:

```python
notify(stock, send, history, date.today())
assert notify(stock, send, history, date.today()) == []
```

If midnight comes between the two lines, the second call sees another day, and the test fails. The next run passes, and nobody finds out why.

What remains can still be slow, such as a test that starts a process. Mark it with `slow`, the marker from M01. While you program, run the fast ones. Before you deliver the work, run all of them.

## Examples

The same check at two speeds. The second starts a real process, with a limit of 30 seconds so that it never waits forever:

```python
# practice/m05/reliable-integration/example/test_list.py
import subprocess
import sys

import pytest

from stockroom.cli import main


def test_list_in_this_process(tmp_path, capsys):
    assert main(["--db", str(tmp_path / "stock.db"), "list"]) == 0
    assert capsys.readouterr().out == ""


@pytest.mark.slow
def test_list_in_a_new_process(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), "list"],
        capture_output=True, text=True, encoding="utf-8", timeout=30)
    assert (result.returncode, result.stdout) == (0, "")
```

```bash
python -m pytest -q -m "not slow" practice/m05/reliable-integration/example
python -m pytest -q -m slow practice/m05/reliable-integration/example
```

## Expected results

```text
$ python -m pytest -q -m "not slow" practice/m05/reliable-integration/example
.                                                                        [100%]
1 passed, 1 deselected in 0.02s
```

```text
$ python -m pytest -q -m slow practice/m05/reliable-integration/example
.                                                                        [100%]
1 passed, 1 deselected in 0.06s
```

Each command ran one test and left out the other, which appears as `deselected`. Without `-m`, both run.

## Common errors

Running a test again until it passes: the cause is still there. Using `time.sleep` to wait for something: it is slow when the wait is too long, and fails when it is too short. Marking with `slow` a test that only fails sometimes: the marker is about time, not about trust. Never running the slow ones: at least one place, such as the automatic checks of the project, must run the whole suite.

## Safety

A test that depends on the network can also have an effect outside, such as sending a message to a real person. Here, `daily_alert` refuses to run without a configured mail server. Do not configure one to make a test pass.

## Guided activity

This suite fails in your environment, because `daily_alert` tries to send an e-mail:

```python
# practice/m05/reliable-integration/start/test_alerts.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.alerts import daily_alert
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture(scope="module")
def history():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteHistory(connection)


@pytest.fixture
def stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


def test_alert_is_recorded(stock, history):
    daily_alert(stock, history)
    assert history.was_sent("MOU-001", date.today())


def test_alert_is_not_repeated(stock, history):
    assert daily_alert(stock, history) == []
```

Run the checker, and do not configure a mail server:

```bash
python practice/check.py m05/reliable-integration
```

Rewrite the suite with `notify(stock, send, history, today)`, the function that `daily_alert` calls. Remove the three dependencies: the network, the clock and the shared history. Keep SQLite, because it is the part that you want to integrate. The tests must prove that a product is not repeated on the same day and that it is sent again on the next day. The second test could not be written with `daily_alert`. Why?

The checker also runs the suite in reverse order. Compare with the [answer](../answers/README.md#fast-and-reliable-integration-tests).

## Summary

Remove the network, the clock and the shared state from the test, and keep the integration that you want to check. Mark what is still slow, and make sure that someone runs it. When a failure does appear, the next module shows how to go from the report to the cause.

## Navigation

[Guide](../../../README.md) · [Previous: Contracts Between Layers](../contract-between-layers/README.md)
