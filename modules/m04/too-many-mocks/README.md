# When There Are Too Many Mocks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Recognize tests tied to the implementation and rewrite them around behavior

## Prerequisites

[Controlling Time and Randomness](../controlling-time/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A test full of mocks can repeat the code line by line: call this, then that, with these arguments. Such a test is tied to the implementation, and it is wrong in both directions:

- It fails when someone reorganizes the code and the result stays the same.
- It passes when a real part has a defect, because the mock answers in its place.

Ask what a user of the function would notice. The test should give an input and check that visible result. Use the real objects when they are fast and have no effect outside, as `Stock` and the rules are. Keep doubles for the border of the program: mail, network, clock.

If a test still needs many doubles, the function may have too many jobs. Consider separating the decision from the communication before writing another mock.

## Examples

Two versions of a function return the names of the products that need restock. Both are correct. Each test runs with both:

```python
# from practice/m04/too-many-mocks/example/test_versions.py
CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def first_version(stock):
    """Return the names of the products that need restock."""
    return [stock.get(sku).name for sku in stock.to_restock()]


def second_version(stock):
    """The same result, reading the products only once."""
    return [p.name for p in stock.products() if needs_restock(p)]


@pytest.mark.parametrize("low_names", [first_version, second_version])
def test_with_a_mock(low_names):
    stock = Mock()
    stock.to_restock.return_value = ["MOU-001"]
    stock.get.return_value = MOUSE
    assert low_names(stock) == ["Mouse"]
    stock.to_restock.assert_called_once_with()
    stock.get.assert_called_once_with("MOU-001")


@pytest.mark.parametrize("low_names", [first_version, second_version])
def test_with_a_real_stock(low_names):
    assert low_names(Stock([CABLE, MOUSE])) == ["Mouse"]
```

```bash
python -m pytest -q --tb=short practice/m04/too-many-mocks/example
```

## Expected results

```text
$ python -m pytest -q --tb=short practice/m04/too-many-mocks/example
.F..                                                                     [100%]
=================================== FAILURES ===================================
_______________________ test_with_a_mock[second_version] _______________________
practice/m04/too-many-mocks/example/test_versions.py:28: in test_with_a_mock
    assert low_names(stock) == ["Mouse"]
           ^^^^^^^^^^^^^^^^
practice/m04/too-many-mocks/example/test_versions.py:20: in second_version
    return [p.name for p in stock.products() if needs_restock(p)]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: 'Mock' object is not iterable
=========================== short test summary info ============================
FAILED practice/m04/too-many-mocks/example/test_versions.py::test_with_a_mock[second_version]
1 failed, 3 passed in 0.03s
```

With the mock, the second version fails because it calls `products()` instead of `to_restock()`. Nobody who uses the function would see a difference. With a real `Stock`, both versions pass, and the test also has a product that must be left out.

## Common errors

Replacing every class except the one under test, as a rule: replace only what is slow, uncertain or outside. Correcting a test like this by adding another `return_value`: it will break again in the next change. Going to the other extreme and forbidding mocks: for a message that must not be sent, checking the call is exactly the right thing.

## Safety

When you replace a double with the real object, first check that it does not reach outside. `Stock` lives in memory. `send_mail` does not, so its place stays with a double.

## Guided activity

This test imitates everything around `notify`, and it checks four calls:

```python
# from practice/m04/too-many-mocks/start/test_alerts.py
def test_notify():
    stock = Mock()
    stock.to_restock.return_value = ["MOU-001"]
    history = Mock()
    history.was_sent.return_value = False
    send = Mock()
    notify(stock, send, history, DAY)
    stock.to_restock.assert_called_once_with()
    history.was_sent.assert_called_once_with("MOU-001", DAY)
    send.assert_called_once()
    history.record.assert_called_once_with("MOU-001", DAY)
```

Run the checker. Why can the test not see the rule of the reorder point?

```bash
python practice/check.py m04/too-many-mocks
```

Rewrite it around what the buyer notices: a product exactly at its reorder point appears in a message, and only once a day. Use a real `Stock` with two products, a fake for the history and a list for the messages. Finish when the checker finds both defects.

Which doubles did you keep, and why? Compare with the [answer](../answers/README.md#when-there-are-too-many-mocks).

## Summary

Check what others notice, not the steps of the code. Use real objects inside the program and doubles at its border. The next module tests the parts that touch files, databases and commands for real.

## Navigation

[Guide](../../../README.md) · [Previous: Controlling Time and Randomness](../controlling-time/README.md)
