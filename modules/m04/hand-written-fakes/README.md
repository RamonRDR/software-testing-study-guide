# Hand-Written Fakes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write a small fake that behaves like the real dependency for the tested rule

## Prerequisites

[Dependencies as Parameters](../dependencies-as-parameters/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A fake is a small working version of a dependency. You write it when the test needs memory: what one call stores, another call must find.

The fake does not have to do everything that the real one does. It has to agree with it in what matters for the tested rule. The rule here is "once a day for each product", so a history has to separate two things: the product and the day.

If the fake is simpler than the rule, two bad things can happen. A correct program fails, or a defect passes because the fake does not see it.

## Examples

This fake forgets the day. `THURSDAY` and `FRIDAY` are two dates in a row:

```python
# from practice/m04/hand-written-fakes/example/test_simple_fake.py
class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return sku in self.sent

    def record(self, sku, day):
        self.sent.add(sku)


def ignore(subject, text):
    pass


def test_the_same_product_is_not_sent_twice_on_one_day():
    history = FakeHistory()
    assert notify(make_stock(), ignore, history, THURSDAY) == ["MOU-001"]
    assert notify(make_stock(), ignore, history, THURSDAY) == []


def test_the_product_is_sent_again_on_the_next_day():
    history = FakeHistory()
    assert notify(make_stock(), ignore, history, THURSDAY) == ["MOU-001"]
    assert notify(make_stock(), ignore, history, FRIDAY) == ["MOU-001"]
```

```bash
python -m pytest -q --tb=short practice/m04/hand-written-fakes/example
```

## Expected results

```text
$ python -m pytest -q --tb=short practice/m04/hand-written-fakes/example
.F                                                                       [100%]
=================================== FAILURES ===================================
________________ test_the_product_is_sent_again_on_the_next_day ________________
practice/m04/hand-written-fakes/example/test_simple_fake.py:40: in test_the_product_is_sent_again_on_the_next_day
    assert notify(make_stock(), ignore, history, FRIDAY) == ["MOU-001"]
E   AssertionError: assert [] == ['MOU-001']
E     
E     Right contains one more item: 'MOU-001'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED practice/m04/hand-written-fakes/example/test_simple_fake.py::test_the_product_is_sent_again_on_the_next_day
1 failed, 1 passed in 0.02s
```

`notify` is correct. It sent `FRIDAY` to `was_sent`, but the fake ignored it and answered that the product was already sent. When a test with a fake fails, there are two suspects: the code and the fake.

## Common errors

Repairing the program because of a fake that is wrong: first compare the fake with the real dependency. Copying the rule into the fake: if it decided when an alert may be sent, the test would check the fake. Letting the fake grow until it needs its own tests: at that point, use the real one, such as SQLite in a temporary file.

## Safety

A fake that receives real data can also store it. Fill it only with invented products and addresses.

## Guided activity

In `practice/m04/hand-written-fakes/start/test_history.py` there is the same `FakeHistory`, and only the test of the same day. Run the checker:

```bash
python practice/check.py m04/hand-written-fakes
```

The missed defect records the day as text, while `notify` asks with a date. In production, the alert would be repeated.

1. Add the test of the next day and run the checker. What does it say, although the program is correct?
2. Correct the fake so that it remembers the product and the day together, and run the checker again.

Why does the test of the same day now find the defect? Compare with the [answer](../answers/README.md#hand-written-fakes).

## Summary

A good fake is small, but it agrees with the real dependency in everything that the rule uses. What the fake ignores, the test cannot see.

## Navigation

[Guide](../../../README.md) · [Previous: Dependencies as Parameters](../dependencies-as-parameters/README.md) · [Next: Replacing Values with monkeypatch](../monkeypatch/README.md)
