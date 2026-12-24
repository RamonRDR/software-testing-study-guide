# Restock Alerts with Test Doubles: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

The fake of the history and the stock are shared:

```python
# practice/m09/restock-alerts-doubles/solution/conftest.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


class FakeHistory:
    """Remember the alerts in memory, by product and day, as SqliteHistory does."""

    def __init__(self):
        self.alerts = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.alerts

    def record(self, sku, day):
        self.alerts.add((sku, day))


@pytest.fixture
def history():
    return FakeHistory()


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
```

The tests of `notify`, without any mock:

```python
# practice/m09/restock-alerts-doubles/solution/test_notify.py
from datetime import date

import pytest

from stockroom.alerts import notify

THURSDAY = date(2027, 1, 14)
FRIDAY = date(2027, 1, 15)


@pytest.fixture
def messages():
    return []


@pytest.fixture
def send(messages):
    return lambda subject, text: messages.append((subject, text))


def test_the_buyer_receives_one_message_with_the_low_products(
        stock, send, history, messages):
    assert notify(stock, send, history, FRIDAY) == ["KEY-001", "MOU-001"]
    assert messages == [("Products to restock: 2", "KEY-001\nMOU-001")]


def test_nothing_is_sent_when_no_product_is_low(stock, send, history, messages):
    stock.receive("KEY-001", 10)
    stock.receive("MOU-001", 10)
    assert notify(stock, send, history, FRIDAY) == []
    assert messages == []


def test_a_second_call_on_the_same_day_sends_nothing(stock, send, history, messages):
    notify(stock, send, history, FRIDAY)
    assert notify(stock, send, history, FRIDAY) == []
    assert len(messages) == 1


def test_a_product_that_becomes_low_later_is_sent_alone(
        stock, send, history, messages):
    notify(stock, send, history, FRIDAY)
    stock.remove("CAB-001", 6)
    assert notify(stock, send, history, FRIDAY) == ["CAB-001"]
    assert messages[1:] == [("Products to restock: 1", "CAB-001")]


def test_the_products_are_sent_again_on_the_next_day(stock, send, history):
    notify(stock, send, history, THURSDAY)
    assert notify(stock, send, history, FRIDAY) == ["KEY-001", "MOU-001"]


@pytest.mark.parametrize("error", [ConnectionRefusedError, TimeoutError])
def test_a_message_that_failed_is_tried_again(stock, send, history, messages, error):
    def broken_send(subject, text):
        raise error("no answer")

    assert notify(stock, broken_send, history, FRIDAY) == []
    assert notify(stock, send, history, FRIDAY) == ["KEY-001", "MOU-001"]
    assert len(messages) == 1
```

And the tests of `daily_alert`, with the only two:

```python
# practice/m09/restock-alerts-doubles/solution/test_daily_alert.py
from datetime import date
from unittest.mock import Mock, patch

import pytest

from stockroom import alerts

FRIDAY = date(2027, 1, 15)


@pytest.fixture
def send_mail(monkeypatch):
    clock = Mock()
    clock.today.return_value = FRIDAY
    monkeypatch.setattr(alerts, "date", clock)
    with patch("stockroom.alerts.send_mail", autospec=True) as double:
        yield double


def test_the_configured_buyer_receives_the_mail(stock, history, send_mail, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    alerts.daily_alert(stock, history)
    send_mail.assert_called_once_with(
        "ana@example.com", "Products to restock: 2", "KEY-001\nMOU-001")


def test_without_configuration_the_default_buyer_receives_it(
        stock, history, send_mail, monkeypatch):
    monkeypatch.delenv("STOCKROOM_BUYER", raising=False)
    alerts.daily_alert(stock, history)
    send_mail.assert_called_once_with(
        "buyer@example.com", "Products to restock: 2", "KEY-001\nMOU-001")


def test_the_alert_belongs_to_the_day_of_the_clock(stock, history, send_mail):
    alerts.daily_alert(stock, history)
    assert history.was_sent("MOU-001", FRIDAY)
    assert alerts.daily_alert(stock, history) == []
```

## Expected result

```text
$ python practice/check.py m09/restock-alerts-doubles --solution
Tests that pass on the correct code: 10
caught  m09-alert-sent-without-products: a message is sent when there is nothing to restock
caught  m09-alert-counts-every-product: the subject counts all the products of the stock
caught  m09-alert-one-message-each: the buyer receives one message for each product
caught  m09-alert-returns-earlier-ones: the result includes products that were not in the message
caught  m09-alert-records-only-first: only the first product of the message is recorded
caught  m09-alert-handles-only-timeout: a refused connection stops the program
caught  alert-recorded-before-sending: an alert that failed is recorded as sent
caught  alert-ignores-buyer: the configured buyer is ignored
caught  m09-alert-dated-tomorrow: the daily alert is recorded on the next day
Planted defects caught: 9 of 9
This does not prove that the suite is complete.
```

## Decisions

**What the original suite proved.** The first test repeated the code line by line. The second only knew that `send` was called. The third replaced `notify` itself, so nothing of the message was tested. The single defect caught was caught by accident: a `Mock` has no `len()`, and the test stopped with a `TypeError`. A failure like that does not say which rule broke.

**One double for each border, and none inside.**

| Dependency | In the tests | Reason |
|---|---|---|
| `Stock` and the rules | The real ones | They are in memory and fast, and they decide who needs restock |
| History | A fake | The rule "once a day" needs memory between two calls |
| `send`, in `notify` | A function that fills a list | Only what was sent matters |
| `send_mail`, in `daily_alert` | A patch with `autospec` | It would reach the network, and its parameters must be respected |
| Date | A mock with a fixed day | The result would change every day |

**The products were chosen to tell the defects apart.** There are three products, and two are low. With a single low product, a message for each product and a record of only the first one would look right. The cable, which is not low, shows a wrong count.

**The second call is where the memory is seen.** The suite never asks whether `record` was called. It calls `notify` again and looks at what the buyer receives. That finds an alert that was not recorded, one recorded only in part and one recorded before a failure, always with the same question.

**Two kinds of failure.** `ConnectionRefusedError` and `TimeoutError` are both `OSError`. With the timeout alone, the defect `m09-alert-handles-only-timeout` would pass, and it is the refused connection that happens when the server is down.

**Here a mock is the best tool.** `daily_alert` creates the `send` function by itself, so there is no parameter to use. The call to `send_mail` is the visible result: the recipient, the subject and the text leave the program there. That is why `assert_called_once_with` is right for this call, and would be wrong for `history.record`.

**Alternatives refused:**

- `SqliteHistory` in memory in place of the fake. It would work and is fast. The fake was chosen because this suite is about the alerts, and a failure in the database should appear in another one. The first extension joins both.
- Checking the log of the failure. It is a good test, and the lesson [Logs and Captured Output](../../../modules/m06/logs-and-captured-output/README.md) has it.
- Changing `daily_alert` to receive the buyer and the clock. It would remove the two patches, but this project does not change the code.

## Extensions

**1. The same tests for both histories.**

```python
# practice/m09/restock-alerts-doubles/extension/test_two_histories.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.database import SqliteHistory

THURSDAY = date(2027, 1, 14)
FRIDAY = date(2027, 1, 15)


class FakeHistory:
    def __init__(self):
        self.alerts = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.alerts

    def record(self, sku, day):
        self.alerts.add((sku, day))


@pytest.fixture(params=["fake", "sqlite"])
def history(request):
    if request.param == "fake":
        yield FakeHistory()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteHistory(connection)


def test_an_alert_counts_for_one_product_and_one_day(history):
    history.record("MOU-001", FRIDAY)
    assert history.was_sent("MOU-001", FRIDAY)
    assert not history.was_sent("MOU-001", THURSDAY)
    assert not history.was_sent("CAB-001", FRIDAY)


def test_recording_twice_changes_nothing(history):
    history.record("MOU-001", FRIDAY)
    history.record("MOU-001", FRIDAY)
    assert history.was_sent("MOU-001", FRIDAY)
```

They protect the fake. If somebody changes `SqliteHistory`, for example to record one alert for each week, the cases of the fake and those of SQLite stop agreeing, and we know that the tests of `notify` started to believe in something that is no longer true.

**2. A programming error must appear.**

```python
# practice/m09/restock-alerts-doubles/extension/test_programming_error.py
from datetime import date

import pytest

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock


class NothingSent:
    def was_sent(self, sku, day):
        return False


def test_an_error_that_is_not_of_the_mail_is_not_hidden():
    def wrong_send(subject):
        """This function forgot the text, so the call raises TypeError."""

    stock = Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])
    with pytest.raises(TypeError):
        notify(stock, wrong_send, NothingSent(), date(2027, 1, 15))
```

The function forgot a parameter, so the call raises `TypeError`. If `notify` had `except Exception`, the error would become a line in the log, the buyer would receive nothing, and it would look like a problem of the mail server. The nine defects do not include this one. The test above finds it.

**3. A change that keeps the behavior.** This is the first line of `notify` in the project:

```python
# from stockroom/alerts.py
    skus = [sku for sku in stock.to_restock() if not history.was_sent(sku, today)]
```

And in the copy, with `from stockroom.rules import needs_restock` at the top of the file:

```python
    skus = [p.sku for p in stock.products()
            if needs_restock(p) and not history.was_sent(p.sku, today)]
```

The result is the same for any stock. In the original suite, two of the three tests fail, because the mock only knows `to_restock`. In the solution, all pass. This is the other complaint of the team, reproduced: a test that fails without a defect teaches people to ignore the failures.

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
