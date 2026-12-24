# M04 Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Answers to the guided activities of M04. Try each activity first. When a question is open, the text says what a good answer needs.

## Kinds of Test Doubles

1. A stub: it only has to answer 12.
2. A spy or a mock. The test needs to know how the function was called.
3. A fake: what one call saves, another must find.
4. None. `decide_order` is a pure rule, so the test calls it directly.

A good answer names what the test wants to know, not only the kind of double.

With `NothingSent()`, the test fails with `assert ['MOU-001'] == []`. The stub always answers that there was no alert, so the second call to `notify` sends the product again. The program is correct, but a stub has no memory.

## Dependencies as Parameters

Add this test to the file:

```python
# from practice/m04/dependencies-as-parameters/solution/test_alerts.py
def test_an_alert_that_failed_is_tried_again():
    history = FakeHistory()
    messages = []

    def broken(subject, text):
        raise ConnectionRefusedError("server is down")

    def send(subject, text):
        messages.append((subject, text))

    assert notify(make_stock(), broken, history, DAY) == []
    assert notify(make_stock(), send, history, DAY) == ["MOU-001"]
    assert messages == [("Products to restock: 1", "MOU-001")]
```

```text
$ python practice/check.py m04/dependencies-as-parameters --solution
Tests that pass on the correct code: 2
caught  alert-recorded-before-sending: an alert that failed is recorded as sent
Planted defects caught: 1 of 1
This does not prove that the suite is complete.
```

The first call returns an empty list, because nothing was sent. The second returns `["MOU-001"]`, because the failed alert was not recorded. With the defect, the history already had the product, and the second call returned an empty list: the buyer would never hear about the mouse on that day.

A good answer checks the second attempt. Checking only the first is not enough, because it returns an empty list with and without the defect.

## Hand-Written Fakes

In step 1, the checker says that the suite must pass on the correct code first. The new test is right and the program is right. The fake is not.

The corrected fake keeps pairs:

```python
# from practice/m04/hand-written-fakes/solution/test_history.py
class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.sent

    def record(self, sku, day):
        self.sent.add((sku, day))
```

And the test of the next day is:

```python
# from practice/m04/hand-written-fakes/solution/test_history.py
def test_the_product_is_sent_again_on_the_next_day():
    history = FakeHistory()
    assert notify(make_stock(), ignore, history, THURSDAY) == ["MOU-001"]
    assert notify(make_stock(), ignore, history, FRIDAY) == ["MOU-001"]
```

```text
$ python practice/check.py m04/hand-written-fakes --solution
Tests that pass on the correct code: 2
caught  alert-repeats: the same product is sent again on the same day
caught  m04-alert-records-day-as-text: the alert is recorded with the day as text
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

With the defect, `record` receives the text `"2026-01-15"` and `was_sent` receives a date. The new fake compares the whole pair, does not find it, and the second call sends the product again. The old fake threw the day away and could not notice.

## Replacing Values with monkeypatch

The value is `"ana@example.com"`, which stays in `STOCKROOM_BUYER`. In reverse order, the test of the default buyer finds it there. The replaced `send_mail` also stays in the module until the end of the run, although here it does not make a test fail.

```python
# from practice/m04/monkeypatch/solution/test_buyer.py
@pytest.fixture
def mails(monkeypatch):
    sent = []

    def send_mail(recipient, subject, text):
        sent.append(recipient)

    monkeypatch.setattr(alerts, "send_mail", send_mail)
    return sent


def test_without_configuration_the_default_buyer_receives_it(mails, monkeypatch):
    monkeypatch.delenv("STOCKROOM_BUYER", raising=False)
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["buyer@example.com"]


def test_the_configured_buyer_receives_the_alert(mails, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]
```

```text
$ python practice/check.py m04/monkeypatch --solution
Tests that pass on the correct code: 2
caught  alert-ignores-buyer: the configured buyer is ignored
caught  m04-buyer-is-required: without a configured buyer the alert stops with an error
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

A good answer uses `delenv` in the first test. With `setenv` alone in the other test, the order no longer matters, but the result would still depend on the variables of the computer.

## Mock Objects and Call Checks

```python
# from practice/m04/mock-objects/solution/test_message.py
def test_the_low_products_are_sent():
    send = Mock()
    history = Mock()
    history.was_sent.return_value = False
    notify(make_stock(), send, history, DAY)
    send.assert_called_once_with("Products to restock: 2", "KEY-001\nMOU-001")


def test_a_failed_message_is_not_recorded():
    send = Mock(side_effect=ConnectionRefusedError("server is down"))
    history = Mock()
    history.was_sent.return_value = False
    notify(make_stock(), send, history, DAY)
    send.assert_called_once()
    history.record.assert_not_called()
```

```text
$ python practice/check.py m04/mock-objects --solution
Tests that pass on the correct code: 2
caught  m04-alert-lists-only-first: the message lists only the first product
caught  alert-recorded-before-sending: an alert that failed is recorded as sent
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

In the old second test, `history.was_sent` was not configured. It returned a `Mock`, which counts as true, so `notify` believed that both alerts had already been sent. It never called `send`, and `record` was not called either, but not for the reason in the name of the test. The line `send.assert_called_once()` prevents this from happening again.

## Where to Patch and autospec

The line is `raise RuntimeError("set STOCKROOM_MAIL_HOST to send mail")`, in `stockroom/mail.py`. A mock would never have reached it.

With the correct place, `m04-send-mail-needs-sender` is still missed. In that defect, `send_mail` requires one more argument, which `daily_alert` does not give. In production every alert would stop with `TypeError`, but a plain mock accepts the old call. With `autospec=True`, the mock has the parameters of the current function and refuses it:

```python
# from practice/m04/where-to-patch/solution/test_daily_alert.py
def test_the_buyer_receives_the_alert(monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    with patch("stockroom.alerts.send_mail", autospec=True) as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once_with("ana@example.com", "Products to restock: 1", "MOU-001")
```

```text
$ python practice/check.py m04/where-to-patch --solution
Tests that pass on the correct code: 1
caught  alert-ignores-buyer: the configured buyer is ignored
caught  m04-send-mail-needs-sender: send_mail requires a sender, and daily_alert does not give one
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

## Controlling Time and Randomness

```python
# practice/m04/controlling-time/solution/test_reference.py
from datetime import date

from stockroom.references import new_reference


class FixedChoice:
    def __init__(self, number):
        self.number = number

    def randrange(self, stop):
        return self.number


def test_reference_has_the_date_and_four_digits():
    reference = new_reference(lambda: date(2026, 1, 5), FixedChoice(42))
    assert reference == "ORD-20260105-0042"
```

```text
$ python practice/check.py m04/controlling-time --solution
Tests that pass on the correct code: 1
caught  reference-drops-zeros: a small number loses its zeros on the left
caught  m04-reference-swaps-day-and-month: the reference has the day before the month
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

January 1 and 4271 would find neither. Month and day are both 01, so changing their order gives the same text, and 4271 already has four digits. A good answer has a month different from the day and a number below 1000. January 5 gives 0105 in one order and 0501 in the other, and 42 needs two zeros.

## When There Are Too Many Mocks

The mock of the stock always answers `["MOU-001"]`. The real rule never runs, so nothing in it can make the test fail.

```python
# practice/m04/too-many-mocks/solution/test_alerts.py
from datetime import date

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock

DAY = date(2026, 1, 15)


class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.sent

    def record(self, sku, day):
        self.sent.add((sku, day))


def test_a_product_at_its_reorder_point_is_sent_once_a_day():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=5, reorder_point=5),
    ])
    history = FakeHistory()
    messages = []

    def send(subject, text):
        messages.append((subject, text))

    notify(stock, send, history, DAY)
    notify(stock, send, history, DAY)
    assert messages == [("Products to restock: 1", "MOU-001")]
```

```text
$ python practice/check.py m04/too-many-mocks --solution
Tests that pass on the correct code: 1
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  alert-repeats: the same product is sent again on the same day
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Two doubles stay. The list with `send` takes the place of the mail server, which is outside the program. The fake takes the place of a history that would live in a database, and it is needed because the test calls `notify` twice. The stock is real, because it is fast and lives in memory.

A good answer also explains what disappeared: the test no longer says that `to_restock` or `was_sent` were called. If they stop being called and the messages stay right, nothing is broken.

[Back to the guide](../../../README.md)
