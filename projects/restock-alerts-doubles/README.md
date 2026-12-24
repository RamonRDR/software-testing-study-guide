# Restock Alerts with Test Doubles

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Test the restock alert service with doubles and without excessive mocking

## Level

Mid-level. Allow 2 to 4 hours.

## Prerequisites

The lessons of M04, above all [Hand-Written Fakes](../../modules/m04/hand-written-fakes/README.md), [Where to Patch and autospec](../../modules/m04/where-to-patch/README.md), [Controlling Time and Randomness](../../modules/m04/controlling-time/README.md) and [When There Are Too Many Mocks](../../modules/m04/too-many-mocks/README.md). The environment is active and the terminal is in the `stockroom` folder.

## Scenario

Every morning, Stockroom warns the buyer about the products that need restock. In the last month there were three complaints: one day the buyer received the same message many times, another day the mail server was down and nobody was warned, and once a message arrived with no product in it.

Each time, the code was corrected in a hurry, and each time the tests passed before and after. The team stopped trusting them. Worse: whenever somebody tidies up `stockroom/alerts.py`, the tests fail, although the buyer receives exactly the same mail.

You will replace this suite with one that speaks about the buyer. It must fail when the buyer would notice something, and stay green when only the inside of the code changes. No real mail may leave the computer.

## Requirements

The suite proves that:

1. The buyer receives one single message, with all the products at or below the reorder point and no other. The subject has how many there are, and the text has one SKU on each line.
2. When no product needs restock, nothing is sent.
3. Each product appears in a message once a day. One that becomes low later on the same day is sent alone, and on the next day all the low ones are sent again.
4. `notify` returns the SKUs that are in the message of that call.
5. When the mail cannot be sent, the program does not stop, and the next call tries again. This applies to any `OSError`, such as a refused connection or a timeout.
6. `daily_alert` writes to the buyer of `STOCKROOM_BUYER`, or to `buyer@example.com` when there is none, and records the alert with the date of the clock.

And in its form:

7. The stock is a real `Stock`. The history is a fake written by you. A mock appears only where the program meets the outside.
8. The tests do not depend on today's date nor on the variables of your computer.
9. The suite passes on the original code and catches the nine planted defects. You change only the files in `practice/m09/restock-alerts-doubles/start`.

## Getting started

The code under test:

```python
# from stockroom/alerts.py
def notify(stock, send, history, today):
    """Send one message with the products that had no alert today.

    send receives the subject and the text. When it raises OSError, the alert is
    not recorded, so the next call tries again. Return the SKUs in the message.
    """
    skus = [sku for sku in stock.to_restock() if not history.was_sent(sku, today)]
    if not skus:
        return []
    try:
        send(f"Products to restock: {len(skus)}", "\n".join(skus))
    except OSError as error:
        logger.error("alert not sent for %s: %s", ", ".join(skus), error)
        return []
    for sku in skus:
        history.record(sku, today)
    logger.info("alert sent for %s", ", ".join(skus))
    return skus


def daily_alert(stock, history):
    """Notify the buyer named in STOCKROOM_BUYER by e-mail."""
    buyer = os.environ.get("STOCKROOM_BUYER", "buyer@example.com")

    def send(subject, text):
        send_mail(buyer, subject, text)

    return notify(stock, send, history, date.today())
```

And the suite that the team does not trust. In it, `ANY` is equal to any value, and `assert_called_with` checks only the last call:

```python
# practice/m09/restock-alerts-doubles/start/test_alerts.py
from datetime import date
from unittest.mock import ANY, Mock

from stockroom import alerts

FRIDAY = date(2027, 1, 15)


def make_mocks():
    stock = Mock()
    stock.to_restock.return_value = ["MOU-001"]
    history = Mock()
    history.was_sent.return_value = False
    return stock, Mock(), history


def test_notify_calls_everything():
    stock, send, history = make_mocks()
    alerts.notify(stock, send, history, FRIDAY)
    stock.to_restock.assert_called_with()
    history.was_sent.assert_called_with("MOU-001", FRIDAY)
    send.assert_called_with(ANY, "MOU-001")
    history.record.assert_called_with("MOU-001", FRIDAY)


def test_notify_catches_the_error():
    stock, send, history = make_mocks()
    send.side_effect = TimeoutError
    alerts.notify(stock, send, history, FRIDAY)
    send.assert_called()


def test_daily_alert(monkeypatch):
    stock, send, history = make_mocks()
    notify = Mock()
    monkeypatch.setattr(alerts, "notify", notify)
    alerts.daily_alert(stock, history)
    notify.assert_called_once()
```

1. Run the checker, as shown in the next section. A single defect is caught. Look at the reason:

```bash
python practice/check.py m09/restock-alerts-doubles --show m09-alert-counts-every-product
```

2. Did a test notice that the subject was wrong? Write down what each of the three tests really proves.
3. List what surrounds `notify` and `daily_alert`: the stock, the history, the function that sends, the variable, the date. For each one, decide whether the real object is fast and stays inside the program. Only then choose a double.
4. Write the fake of the history. Compare it with `SqliteHistory`, in `stockroom/database.py`: which two things does the real one distinguish?
5. Test `notify` first. It receives everything as a parameter, so it needs no patch. A list and a small function are enough to collect the messages.
6. Finish with `daily_alert`, and test there only what it adds: the buyer, the mail function and the date.

## Check your work

```bash
python practice/check.py m09/restock-alerts-doubles
```

If a defect is missed, think about the buyer: on which day, and with which products, would this person notice it? Several defects only appear with two low products, or in the second call.

The checker cannot see whether:

- you use more mocks than you need. A suite full of them can also catch the nine defects;
- the tests would survive a change that keeps the behavior, which was the other complaint of the team. The third extension tests exactly this;
- your fake agrees with the real history.

The rubric has a line for the first point. Compare with the [solution](solution/README.md) at the end.

## Rubric

| Criterion | Needs work | Good | Excellent |
|---|---|---|---|
| Excessive mocking | Mocks for the stock or the history, or tests that check the order of the internal calls | Mocks only for the mail function and the clock | For each double, the author can say what would go wrong with the real object |
| What is checked | Calls to `was_sent`, `record` or `to_restock` | The messages, the return value and what the next call does | The test names can be read to the buyer |
| Fake of the history | It ignores the day or the product, or decides by itself when to send | It remembers product and day | It has as few lines as the real contract allows, and its agreement with the real one was checked |
| Data | One low product, always the same | Two low products and one that is not | Each defect of quantity is visible: a count of 1, 2 and 3 gives different results |
| Time and environment | The result changes at midnight or with the variables of the computer | Fixed dates, and variables controlled by `monkeypatch` | The preparation is in one place, and nothing remains changed after the test |

## Extensions

1. After the lesson [Contracts Between Layers](../../modules/m05/contract-between-layers/README.md), run the same tests against your fake and against `SqliteHistory`. What do these tests protect?
2. `notify` treats only `OSError`. What should happen when `send` has a programming error? Write a test, and say which defect it would find that the checker does not have.
3. In a copy of the project, write the first line of `notify` in another way, reading `stock.products()` and using `needs_restock`. Run the original suite and yours. What do you conclude?

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
