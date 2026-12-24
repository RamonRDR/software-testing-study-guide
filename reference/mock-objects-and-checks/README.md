# Mock Objects and Checks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Objects of `unittest.mock` that take the place of a dependency and remember their calls. Check only the calls that others count on.

## `Mock`

**Purpose:** Creates an object that accepts any call. Configure every answer that the code uses: here the forgotten one counts as true, and no alert is sent.

**Signature:** `Mock(spec=None, side_effect=None, return_value=DEFAULT, wraps=None, name=None, spec_set=None, unsafe=False, **kwargs)`

**Example:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_an_unconfigured_mock_counts_as_true():
    history = Mock()
    assert bool(history.was_sent("MOU-001", FRIDAY)) is True
    assert notify(make_stock(), Mock(), history, FRIDAY) == []
```

**Lesson:** [Mock Objects and Call Checks](../../modules/m04/mock-objects/README.md)

## `return_value`

**Purpose:** Chooses what every call returns. To give different answers to different calls, use `side_effect`.

**Signature:** `mock.method.return_value = value`

**Example:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_a_chosen_number():
    rng = Mock()
    rng.randrange.return_value = 427
    assert new_reference(lambda: FRIDAY, rng) == "ORD-20270115-0427"
```

**Lesson:** [Mock Objects and Call Checks](../../modules/m04/mock-objects/README.md), [Controlling Time and Randomness](../../modules/m04/controlling-time/README.md)

## `side_effect`

**Purpose:** Raises an exception, or uses one item of a list for each call. When the list ends, the next call raises `StopIteration`.

**Signature:** `Mock(side_effect=effect)`

**Example:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_a_failed_alert_works_the_next_time():
    send = Mock(side_effect=[ConnectionRefusedError("server is down"), None])
    history = make_history()
    assert notify(make_stock(), send, history, FRIDAY) == []
    assert notify(make_stock(), send, history, FRIDAY) == ["MOU-001"]
```

**Lesson:** [Mock Objects and Call Checks](../../modules/m04/mock-objects/README.md)

## `assert_called_once_with`

**Purpose:** Requires exactly one call, with these arguments. It compares all of them, so a detail that nobody promised can break the test.

**Signature:** `mock.assert_called_once_with(*args, **kwargs)`

**Example:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_the_message_lists_the_low_products():
    send = Mock()
    notify(make_stock(), send, make_history(), FRIDAY)
    send.assert_called_once_with("Products to restock: 1", "MOU-001")
```

**Lesson:** [Mock Objects and Call Checks](../../modules/m04/mock-objects/README.md)

## `assert_called_once`

**Purpose:** Requires exactly one call and ignores its arguments. Do not forget the parentheses: without them, nothing is checked.

**Signature:** `mock.assert_called_once()`

**Example:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_two_low_products_need_one_message():
    stock = make_stock()
    stock.add(Product("KEY-001", "Keyboard", quantity=1, reorder_point=2))
    send = Mock()
    notify(stock, send, make_history(), FRIDAY)
    send.assert_called_once()
```

**Lesson:** [Where to Patch and autospec](../../modules/m04/where-to-patch/README.md), [Mock Objects and Call Checks](../../modules/m04/mock-objects/README.md)

## `assert_not_called`

**Purpose:** Requires that there was no call. It also passes when the code stopped earlier for another reason, so keep a second test where the call does happen.

**Signature:** `mock.assert_not_called()`

**Example:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_nothing_is_sent_twice_on_one_day():
    send = Mock()
    notify(make_stock(), send, make_history(was_sent=True), FRIDAY)
    send.assert_not_called()
```

**Lesson:** [Mock Objects and Call Checks](../../modules/m04/mock-objects/README.md)

## `call_args`

**Purpose:** Gives the arguments of the last call, to check only the part that matters. It is `None` when there was no call.

**Signature:** `mock.call_args`, with `args` and `kwargs`

**Example:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_the_text_has_one_line_for_each_product():
    send = Mock()
    notify(make_stock(), send, make_history(), FRIDAY)
    subject, text = send.call_args.args
    assert text.splitlines() == ["MOU-001"]
```

**Lesson:** [Mock Objects and Call Checks](../../modules/m04/mock-objects/README.md), [When There Are Too Many Mocks](../../modules/m04/too-many-mocks/README.md)

## `call_args_list`

**Purpose:** Gives all the calls in order. The mock keeps the argument itself and not a copy, so a list that changes later also changes here.

**Signature:** `mock.call_args_list`, compared with a list of `call(...)`

**Example:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_each_day_is_recorded():
    history = make_history()
    for day in (FRIDAY, SATURDAY):
        notify(make_stock(), Mock(), history, day)
    assert history.record.call_args_list == [
        call("MOU-001", FRIDAY), call("MOU-001", SATURDAY)]
```

**Lesson:** [Mock Objects and Call Checks](../../modules/m04/mock-objects/README.md), [When There Are Too Many Mocks](../../modules/m04/too-many-mocks/README.md)

## `create_autospec`

**Purpose:** Creates a mock with the methods and parameters of the real object, which refuses impossible calls. With a class, `instance=True` imitates an object of that class.

**Signature:** `create_autospec(spec, spec_set=False, instance=False, *, unsafe=False, **kwargs)`

**Example:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_the_history_refuses_a_call_without_the_day():
    history = create_autospec(SqliteHistory, instance=True)
    with pytest.raises(TypeError, match="missing a required argument: 'day'"):
        history.was_sent("MOU-001")
```

**Lesson:** [Where to Patch and autospec](../../modules/m04/where-to-patch/README.md)

## `MagicMock`

**Purpose:** Is a `Mock` that also works with `with`, `len` and other operations of Python. It is what `patch` creates by default.

**Signature:** `MagicMock(...)`, with the arguments of `Mock`

**Example:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_only_magicmock_works_with_with():
    with MagicMock() as server:
        server.send_message("text")
    with pytest.raises(TypeError):
        with Mock():
            pass
```

**Lesson:** [Mock Objects and Call Checks](../../modules/m04/mock-objects/README.md), [Where to Patch and autospec](../../modules/m04/where-to-patch/README.md)

## Run the examples

All the examples pass:

```text
$ python -m pytest -q practice/m10/mock-objects-and-checks
..........                                                               [100%]
10 passed in 0.03s
```

## Navigation

[Guide](../../README.md) · [Previous: Built-in Fixtures](../built-in-fixtures/README.md) · [Next: Patching Tools](../patching-tools/README.md)
