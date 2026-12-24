# Kinds of Test Doubles

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Distinguish stub, fake, spy and mock by what each one is for

## Prerequisites

[Isolation and Test Order](../../../modules/m03/isolation-and-order/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Some code uses something that a test should not touch for real, such as a mail server. A test double is a function or an object that takes its place during the test.

In Stockroom, `notify` warns the buyer about the products that need restock, once a day for each one. It receives two things that belong outside: `send`, a function that delivers a message, and `history`, an object that remembers which alerts were sent.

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
```

Doubles have names that say what each one is for:

- A **stub** gives a fixed answer, to lead the code down the path that you want.
- A **spy** writes down how it was called, and the test looks at the notes afterwards.
- A **fake** really works, but in a simpler way, for example in memory instead of in a database.
- A **mock** also records its calls, and the test asks the mock itself whether the expected call happened.

## Examples

Each test needs a different thing from its doubles. `make_stock` gives a stock with one product below its reorder point:

```python
# from practice/m04/kinds-of-doubles/example/test_kinds.py
def make_stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


class NothingSent:
    def was_sent(self, sku, day):
        return False

    def record(self, sku, day):
        pass


class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return sku in self.sent

    def record(self, sku, day):
        self.sent.add(sku)


def ignore(subject, text):
    pass


def test_stub_a_product_without_alert_is_included():
    assert notify(make_stock(), ignore, NothingSent(), DAY) == ["MOU-001"]


def test_spy_the_message_lists_the_product():
    messages = []

    def send(subject, text):
        messages.append((subject, text))

    notify(make_stock(), send, NothingSent(), DAY)
    assert messages == [("Products to restock: 1", "MOU-001")]


def test_fake_the_second_alert_of_the_day_is_empty():
    history = FakeHistory()
    notify(make_stock(), ignore, history, DAY)
    assert notify(make_stock(), ignore, history, DAY) == []


def test_mock_the_message_is_sent_once():
    send = Mock()
    notify(make_stock(), send, NothingSent(), DAY)
    send.assert_called_once_with("Products to restock: 1", "MOU-001")
```

`Mock` comes from the standard library, and a later lesson explains it. For now, read only the last line of its test.

```bash
python -m pytest -q practice/m04/kinds-of-doubles/example
```

## Expected results

```text
$ python -m pytest -q practice/m04/kinds-of-doubles/example
....                                                                     [100%]
4 passed in 0.02s
```

`NothingSent` is a stub: it always answers that there was no alert. The function `send` of the second test is a spy: it fills the list `messages`. `FakeHistory` is a fake, because the second call to `notify` sees what the first one recorded. The function `ignore` has no part in the result. It is there only because `notify` requires it.

## Common errors

Choosing the double by its name instead of by the question of the test: first decide what you want to know. Calling every double a mock: nobody can tell from the name if it answers, remembers or checks. Replacing code that is fast and has no effect outside: use the real `Stock` and the real rules.

## Safety

A double exists so that the test does not reach the real thing. In this module no test sends a message, and all the addresses end in `example.com`, a domain reserved for examples.

## Guided activity

Say which kind of double fits each test, or if none is needed:

1. The cost of an order uses a price from a service. The test wants the price to be 12.
2. The test must show which address received the message.
3. An order is saved, and later the same test reads it back.
4. `decide_order` must refuse an order that is not paid.

Then open `practice/m04/kinds-of-doubles/example/test_kinds.py`. In the test of the fake, replace `FakeHistory()` with `NothingSent()`. Before running it, write down what will fail:

```bash
python -m pytest -q --tb=short practice/m04/kinds-of-doubles/example
```

Undo the change at the end. Compare with the [answer](../answers/README.md#kinds-of-test-doubles).

## Summary

A double takes the place of something outside. A stub answers, a spy records, a fake works in a simpler way, and a mock checks its calls. Begin with what the test wants to know.

## Navigation

[Guide](../../../README.md) · [Next: Dependencies as Parameters](../dependencies-as-parameters/README.md)
