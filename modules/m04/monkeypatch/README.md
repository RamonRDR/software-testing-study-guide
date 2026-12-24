# Replacing Values with monkeypatch

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Replace attributes and environment variables only during a test

## Prerequisites

[Hand-Written Fakes](../hand-written-fakes/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Not all code receives its dependencies. `daily_alert` calls `send_mail` directly and reads the buyer from an environment variable, a named value that the system gives to a program. To test it without changing it, you replace those values from outside.

The danger is what comes afterwards. A module and `os.environ` are shared by all the tests of the run, so a replacement that nobody undoes reaches the next test.

`monkeypatch` is a fixture of pytest that makes the change and undoes it when the test ends, even if the test failed:

- `monkeypatch.setattr(alerts, "send_mail", replacement)` changes an attribute of a module or object.
- `monkeypatch.setenv("NAME", "value")` sets an environment variable.
- `monkeypatch.delenv("NAME", raising=False)` removes it, without an error if it did not exist.

## Examples

In both files, a fixture replaces `send_mail` with a spy that keeps the recipient:

```python
# from practice/m04/monkeypatch/example/test_by_hand.py
@pytest.fixture
def mails(monkeypatch):
    sent = []

    def send_mail(recipient, subject, text):
        sent.append(recipient)

    monkeypatch.setattr(alerts, "send_mail", send_mail)
    return sent
```

The first file sets the variable by hand:

```python
# from practice/m04/monkeypatch/example/test_by_hand.py
def test_the_configured_buyer_receives_the_alert(mails):
    os.environ["STOCKROOM_BUYER"] = "ana@example.com"
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]


def test_without_configuration_the_default_buyer_receives_it(mails):
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["buyer@example.com"]
```

The second uses `monkeypatch` for the variable too:

```python
# from practice/m04/monkeypatch/example/test_with_monkeypatch.py
def test_the_configured_buyer_receives_the_alert(mails, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]


def test_without_configuration_the_default_buyer_receives_it(mails, monkeypatch):
    monkeypatch.delenv("STOCKROOM_BUYER", raising=False)
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["buyer@example.com"]
```

```bash
python -m pytest -q --tb=short practice/m04/monkeypatch/example/test_by_hand.py
python -m pytest -q --tb=short practice/m04/monkeypatch/example/test_with_monkeypatch.py
```

## Expected results

In the first file, the first test passes, and the second receives the buyer that the first left behind:

```text
$ python -m pytest -q --tb=short practice/m04/monkeypatch/example/test_by_hand.py
.F                                                                       [100%]
=================================== FAILURES ===================================
___________ test_without_configuration_the_default_buyer_receives_it ___________
practice/m04/monkeypatch/example/test_by_hand.py:42: in test_without_configuration_the_default_buyer_receives_it
    assert mails == ["buyer@example.com"]
E   AssertionError: assert ['ana@example.com'] == ['buyer@example.com']
E     
E     At index 0 diff: 'ana@example.com' != 'buyer@example.com'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED practice/m04/monkeypatch/example/test_by_hand.py::test_without_configuration_the_default_buyer_receives_it
1 failed, 1 passed in 0.02s
```

In the second file, each test decides the whole environment that it needs:

```text
$ python -m pytest -q --tb=short practice/m04/monkeypatch/example/test_with_monkeypatch.py
..                                                                       [100%]
2 passed in 0.01s
```

## Common errors

Not using `delenv` because the variable does not exist on your computer: it may exist on another one. "AttributeError: ... has no attribute 'send_mial'": `setattr` refuses a name that does not exist, which protects you from spelling mistakes. Replacing the function that you want to test: then the test checks only the replacement. Using `monkeypatch` when the function already has a parameter: pass the argument.

## Safety

Replace the function that reaches outside before you call the code. If you forget it here, `send_mail` stops with an error, because `STOCKROOM_MAIL_HOST` is not set. A real project may not have that protection.

## Guided activity

These two tests pass in the order of the file, but they change two things and undo neither. A `lambda` is a small function written in one line:

```python
# from practice/m04/monkeypatch/start/test_buyer.py
def test_without_configuration_the_default_buyer_receives_it():
    mails = []
    alerts.send_mail = lambda recipient, subject, text: mails.append(recipient)
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["buyer@example.com"]


def test_the_configured_buyer_receives_the_alert():
    mails = []
    alerts.send_mail = lambda recipient, subject, text: mails.append(recipient)
    os.environ["STOCKROOM_BUYER"] = "ana@example.com"
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]
```

The checker also runs this suite from the last test to the first:

```bash
python practice/check.py m04/monkeypatch
```

Which value goes from one test to the other? Rewrite both changes with `monkeypatch`. The replacement of `send_mail` is the same in both tests, so it can become a fixture. Finish when the checker finds both defects, and compare with the [answer](../answers/README.md#replacing-values-with-monkeypatch).

## Summary

`monkeypatch` replaces an attribute or a variable only during the test. Use it for code that looks for its own dependencies, and say in each test the environment that it needs.

## Navigation

[Guide](../../../README.md) · [Previous: Hand-Written Fakes](../hand-written-fakes/README.md) · [Next: Mock Objects and Call Checks](../mock-objects/README.md)
