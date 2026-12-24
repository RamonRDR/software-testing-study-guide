# Mock Objects and Call Checks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Configure a mock and verify only the calls that are part of the contract

## Prerequisites

[Replacing Values with monkeypatch](../monkeypatch/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

`Mock`, from the standard library module `unittest.mock`, creates an object that accepts any call and remembers it. You do not have to write a class for each double. You configure two things:

- `history.was_sent.return_value = False` chooses what the call returns.
- `Mock(side_effect=error)` makes the call raise that error.

Then the test asks the mock about the calls. `assert_called_once_with(...)` requires exactly one call with these arguments, and `assert_not_called()` requires none.

What you did not configure also answers: the call returns another `Mock`, and in an `if` it counts as true. A mock that was not configured can therefore send the code down the wrong path without a warning.

```pycon
>>> from unittest.mock import Mock
>>> history = Mock()
>>> bool(history.was_sent("MOU-001"))
True
>>> history.was_sent.return_value = False
>>> history.was_sent("MOU-001")
False
```

Check only the calls that are part of the contract, which is what others count on. For `notify`, that is the message that was sent and the alert that was recorded. How often it asked the history is a detail.

## Examples

Both doubles are mocks here, and `make_stock` gives the stock with 3 mice that you already know:

```python
# from practice/m04/mock-objects/example/test_calls.py
def test_the_message_is_sent_and_recorded():
    send = Mock()
    history = Mock()
    history.was_sent.return_value = False
    notify(make_stock(), send, history, DAY)
    send.assert_called_once_with("Products to restock: 1", "MOU-001")
    history.record.assert_called_once_with("MOU-001", DAY)


def test_nothing_is_sent_twice_on_one_day():
    send = Mock()
    history = Mock()
    history.was_sent.return_value = True
    notify(make_stock(), send, history, DAY)
    send.assert_not_called()
```

```bash
python -m pytest -q practice/m04/mock-objects/example
```

## Expected results

```text
$ python -m pytest -q practice/m04/mock-objects/example
..                                                                       [100%]
2 passed in 0.01s
```

The first test says exactly which message must be sent and what must be recorded. It says nothing about `was_sent`, which is only the way to get there. The second test changes one answer of the history and requires that nothing is sent.

## Common errors

Writing `assert send.assert_called_once` without parentheses: that is the method itself, which is always true, so the test never fails. Checking only `send.called`: it says that a call happened, not that it was the right one. Checking every call: the test then fails when someone reorganizes the code without changing the result. Using a mock where one real value is enough: a `Product` is easier to read than its imitation.

## Safety

A mock hides the consequences of a call. If the code deletes a file through a mock, the test passes and the file stays. That is safe, but it does not prove that the real deletion works.

## Guided activity

The two tests of `practice/m04/mock-objects/start` pass, and neither one finds its defect:

```python
# from practice/m04/mock-objects/start/test_message.py
def make_stock():
    return Stock([
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_the_low_products_are_sent():
    send = Mock()
    history = Mock()
    history.was_sent.return_value = False
    notify(make_stock(), send, history, DAY)
    assert send.called


def test_a_failed_message_is_not_recorded():
    send = Mock()
    history = Mock()
    notify(make_stock(), send, history, DAY)
    history.record.assert_not_called()
```

```bash
python practice/check.py m04/mock-objects
```

1. The first test accepts any message. Require the exact one. The two SKUs are separated by a line break, written as `\n` inside the string.
2. The second test promises a message that failed, but its `send` never fails. And what does `history.was_sent` answer here? Configure both mocks, and also require that there was one attempt to send.

Run the checker again and compare with the [answer](../answers/README.md#mock-objects-and-call-checks).

## Summary

Configure what the mock answers, and then check the calls that others count on. An answer that you did not choose counts as true, and it can make a test pass for the wrong reason.

## Navigation

[Guide](../../../README.md) · [Previous: Replacing Values with monkeypatch](../monkeypatch/README.md) · [Next: Where to Patch and autospec](../where-to-patch/README.md)
