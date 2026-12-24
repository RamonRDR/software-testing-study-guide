# Dependencies as Parameters

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Pass a dependency in so that a test can replace it without patching

## Prerequisites

[Kinds of Test Doubles](../kinds-of-doubles/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A dependency is something that a function needs in order to do its work: a mail server, a price list, a clock. When the function looks for it by itself, the test has no easy way to replace it. Compare `notify` with the function that calls it:

```python
# from stockroom/alerts.py
def daily_alert(stock, history):
    """Notify the buyer named in STOCKROOM_BUYER by e-mail."""
    buyer = os.environ.get("STOCKROOM_BUYER", "buyer@example.com")

    def send(subject, text):
        send_mail(buyer, subject, text)

    return notify(stock, send, history, date.today())
```

`daily_alert` finds the buyer, the mail function and the date on its own. `notify` receives everything, so a test only has to pass something else. This is called dependency injection, and in Python it needs no library: a function is a value and can be an argument, like a number.

The decisions stay in the function that receives. The one that searches becomes short and has little left to test.

## Examples

`restock_cost` needs a price, but it does not care where the price comes from:

```python
# practice/m04/dependencies-as-parameters/example/test_cost.py
from stockroom.rules import Product

PRICES = {"CAB-001": 3, "MOU-001": 12}


def restock_cost(product, amount, price_of):
    """Return what amount units cost. price_of receives the SKU."""
    return amount * price_of(product.sku)


def test_cost_multiplies_the_price_by_the_amount():
    mouse = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
    assert restock_cost(mouse, 10, PRICES.get) == 120
```

In production, `price_of` could ask a service. Here it is the method `get` of a dictionary, passed without parentheses: `PRICES.get` is the function itself, while `PRICES.get("MOU-001")` would already be the number.

```bash
python -m pytest -q practice/m04/dependencies-as-parameters/example
```

## Expected results

```text
$ python -m pytest -q practice/m04/dependencies-as-parameters/example
.                                                                        [100%]
1 passed in 0.01s
```

10 units at 12 each cost 120. The test controls the price because the function asks for it as a parameter.

## Common errors

"TypeError: 'int' object is not callable": you passed the result of a function, not the function. Passing a dependency that nobody replaces: a pure rule such as `needs_restock` can be called directly. Adding a parameter such as `testing=True`: the test then runs a different path from the real one. Replace the dependency and leave the path the same.

## Safety

Injection makes accidents harder, because the test decides what is called. A default value reduces that protection: if a parameter `send` had the real mail function as its default, a test that forgot it would try to send mail.

## Guided activity

The folder `practice/m04/dependencies-as-parameters/start` has one test of `notify`, with a day in `DAY` and a stock with 3 mice, below the reorder point:

```python
# from practice/m04/dependencies-as-parameters/start/test_alerts.py
class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return sku in self.sent

    def record(self, sku, day):
        self.sent.add(sku)


def test_the_message_lists_the_product():
    messages = []

    def send(subject, text):
        messages.append((subject, text))

    assert notify(make_stock(), send, FakeHistory(), DAY) == ["MOU-001"]
    assert messages == [("Products to restock: 1", "MOU-001")]
```

It checks only a message that arrives. Run the checker to see the defect that it misses:

```bash
python practice/check.py m04/dependencies-as-parameters
```

A real server that fails when you ask it to is hard to find, but here `send` is a parameter. Add a second test. Call `notify` with a `send` that raises `ConnectionRefusedError("server is down")`, and then again, on the same day and with the same history, with a `send` that works. What should each call return? `ConnectionRefusedError` is a kind of `OSError`, so `notify` handles it. Run the checker again and compare with the [answer](../answers/README.md#dependencies-as-parameters).

## Summary

Receive as a parameter what comes from outside. The test passes something simple in its place, and can even choose when it fails.

## Navigation

[Guide](../../../README.md) · [Previous: Kinds of Test Doubles](../kinds-of-doubles/README.md) · [Next: Hand-Written Fakes](../hand-written-fakes/README.md)
