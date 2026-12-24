# Patching Tools

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Ways to replace a value only during a test, when the code does not receive it as a parameter.

## `monkeypatch.setattr`

**Purpose:** Replaces an attribute of a module or object until the test ends. Use the module that calls the name. A name that does not exist gives an error.

**Signature:** `monkeypatch.setattr(target, name, value, raising=True)`

**Example:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_the_text_of_the_mail(monkeypatch):
    texts = []
    monkeypatch.setattr(alerts, "send_mail", lambda to, subject, text: texts.append(text))
    alerts.daily_alert(make_stock(), NothingSent())
    assert texts == ["MOU-001"]
```

**Lesson:** [Replacing Values with monkeypatch](../../modules/m04/monkeypatch/README.md)

## `monkeypatch.setenv`

**Purpose:** Sets an environment variable during the test. The value must be text. Code that read the variable when it was imported does not see the change.

**Signature:** `monkeypatch.setenv(name, value, prepend=None)`

**Example:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_the_configured_buyer(mails, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]
```

**Lesson:** [Replacing Values with monkeypatch](../../modules/m04/monkeypatch/README.md)

## `monkeypatch.delenv`

**Purpose:** Removes an environment variable during the test. With `raising=False`, it also works on a computer where the variable does not exist.

**Signature:** `monkeypatch.delenv(name, raising=True)`

**Example:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_mail_needs_a_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)
    with pytest.raises(RuntimeError, match="set STOCKROOM_MAIL_HOST"):
        send_mail("ana@example.com", "subject", "text")
```

**Lesson:** [Replacing Values with monkeypatch](../../modules/m04/monkeypatch/README.md)

## `patch`

**Purpose:** Puts a mock in the place of a name inside the `with` block. Write the module that uses the name, not the one that defines it, or the real function runs.

**Signature:** `patch(target, new=DEFAULT, spec=None, create=False, spec_set=None, autospec=None, new_callable=None, *, unsafe=False, **kwargs)`

**Example:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_one_mail_is_sent():
    with patch("stockroom.alerts.send_mail") as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once()
```

**Lesson:** [Where to Patch and autospec](../../modules/m04/where-to-patch/README.md)

## `autospec`

**Purpose:** Makes the mock refuse calls that the real function would refuse. It checks the parameters, not whether the values make sense.

**Signature:** `patch(target, autospec=True)`

**Example:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_a_call_without_subject_is_refused():
    with patch("stockroom.alerts.send_mail", autospec=True):
        with pytest.raises(TypeError, match="missing a required argument: 'subject'"):
            alerts.send_mail("ana@example.com")
```

**Lesson:** [Where to Patch and autospec](../../modules/m04/where-to-patch/README.md)

## `patch.object`

**Purpose:** Does the same as `patch`, but receives the module or object itself and the name of the attribute. The rule about the place is the same.

**Signature:** `patch.object(target, attribute, new=DEFAULT, spec=None, create=False, spec_set=None, autospec=None, new_callable=None, *, unsafe=False, **kwargs)`

**Example:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_nothing_low_sends_nothing():
    with patch.object(alerts, "send_mail", autospec=True) as mail:
        alerts.daily_alert(Stock(), NothingSent())
    mail.assert_not_called()
```

**Lesson:** [Where to Patch and autospec](../../modules/m04/where-to-patch/README.md)

## `patch.dict`

**Purpose:** Changes items of a dictionary, such as `os.environ`, only inside the block. With `clear=True` it empties the dictionary first, including the variables that the system needs.

**Signature:** `patch.dict(in_dict, values=(), clear=False, **kwargs)`

**Example:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_the_buyer_only_inside_the_block(mails):
    with patch.dict(os.environ, {"STOCKROOM_BUYER": "ana@example.com"}):
        alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]
```

**Lesson:** [Replacing Values with monkeypatch](../../modules/m04/monkeypatch/README.md)

## Run the examples

All the examples pass:

```text
$ python -m pytest -q practice/m10/patching-tools
.......                                                                  [100%]
7 passed in 0.02s
```

## Navigation

[Guide](../../README.md) · [Previous: Mock Objects and Checks](../mock-objects-and-checks/README.md) · [Next: Integration Patterns](../integration-patterns/README.md)
