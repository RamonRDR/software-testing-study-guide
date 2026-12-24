# Where to Patch and autospec

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Patch the name where it is looked up and reject calls the real object would reject

## Prerequisites

[Mock Objects and Call Checks](../mock-objects/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

`patch`, also from `unittest.mock`, does two things in one step: it puts a mock in place of a name and gives the original back at the end of the `with` block. The name is written as text, with the module first.

Which module? `alerts.py` begins with this line:

```python
from stockroom.mail import send_mail
```

It creates a second name, `stockroom.alerts.send_mail`, for the same function. `daily_alert` uses that name. If you replace the name in `stockroom.mail`, the one in `stockroom.alerts` still refers to the real function. The rule is to patch the name in the module that uses it.

There is a second trap. A plain mock accepts any arguments, even those that the real function would refuse. With `autospec=True`, the mock copies the parameters of the real function and raises `TypeError` for a call that does not fit.

## Examples

The same test, with the patch in two places. A fixture with `autouse=True` runs for each test without being asked. This one makes sure that no mail server is configured:

```python
# from practice/m04/where-to-patch/example/test_where.py
@pytest.fixture(autouse=True)
def no_mail_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)


def test_patch_where_the_function_is_defined():
    with patch("stockroom.mail.send_mail") as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once()


def test_patch_where_the_name_is_used():
    with patch("stockroom.alerts.send_mail") as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once()
```

The second file calls `send_mail` in an impossible way, without a subject and a text:

```python
# practice/m04/where-to-patch/example/test_autospec.py
from unittest.mock import patch

import pytest

from stockroom import alerts


def test_a_plain_patch_accepts_an_impossible_call():
    with patch("stockroom.alerts.send_mail") as mail:
        alerts.send_mail("ana@example.com")
    mail.assert_called_once_with("ana@example.com")


def test_autospec_refuses_it_like_the_real_function():
    with patch("stockroom.alerts.send_mail", autospec=True):
        with pytest.raises(TypeError, match="missing a required argument: 'subject'"):
            alerts.send_mail("ana@example.com")
```

```bash
python -m pytest -q --tb=short practice/m04/where-to-patch/example/test_where.py
python -m pytest -q --tb=short practice/m04/where-to-patch/example/test_autospec.py
```

## Expected results

In the first file, the patch in `stockroom.mail` did not reach `daily_alert`. The real `send_mail` was called, and it stopped because there was no server:

```text
$ python -m pytest -q --tb=short practice/m04/where-to-patch/example/test_where.py
F.                                                                       [100%]
=================================== FAILURES ===================================
___________________ test_patch_where_the_function_is_defined ___________________
practice/m04/where-to-patch/example/test_where.py:30: in test_patch_where_the_function_is_defined
    alerts.daily_alert(make_stock(), NothingSent())
stockroom/alerts.py:38: in daily_alert
    return notify(stock, send, history, date.today())
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
stockroom/alerts.py:21: in notify
    send(f"Products to restock: {len(skus)}", "\n".join(skus))
stockroom/alerts.py:36: in send
    send_mail(buyer, subject, text)
stockroom/mail.py:11: in send_mail
    raise RuntimeError("set STOCKROOM_MAIL_HOST to send mail")
E   RuntimeError: set STOCKROOM_MAIL_HOST to send mail
=========================== short test summary info ============================
FAILED practice/m04/where-to-patch/example/test_where.py::test_patch_where_the_function_is_defined
1 failed, 1 passed in 0.03s
```

In the second, both tests pass. The plain patch accepted a call that would break in production, and `autospec` refused it:

```text
$ python -m pytest -q --tb=short practice/m04/where-to-patch/example/test_autospec.py
..                                                                       [100%]
2 passed in 0.01s
```

## Common errors

Patching the module that defines the function, although another one imported the name: the real function runs. Giving up `autospec` because it raises `TypeError`: read the message first, since the call may really be wrong. Using `patch` when the code receives the dependency as a parameter: pass the double. Expecting too much from `autospec`: it checks the parameters, not whether the values make sense.

## Safety

A patch in the wrong place runs the real thing. Before you patch something that sends, pays or deletes, make sure that the test environment has no real address or password, as the fixture `no_mail_server` does.

## Guided activity

The test in `practice/m04/where-to-patch/start` has the patch in the wrong place:

```python
# from practice/m04/where-to-patch/start/test_daily_alert.py
def test_the_buyer_receives_the_alert(monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    with patch("stockroom.mail.send_mail") as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once_with("ana@example.com", "Products to restock: 1", "MOU-001")
```

Run the checker and find, in the output, the line that shows the real function running:

```bash
python practice/check.py m04/where-to-patch
```

Then work in two steps, with the checker after each one:

1. Correct the place of the patch. Which defect is still missed, and what would happen in production?
2. Add `autospec=True`.

Compare with the [answer](../answers/README.md#where-to-patch-and-autospec).

## Summary

Patch the name where it is used, not where it was born. Use `autospec=True`, so that the mock refuses the calls that the real function would refuse.

## Navigation

[Guide](../../../README.md) · [Previous: Mock Objects and Call Checks](../mock-objects/README.md) · [Next: Controlling Time and Randomness](../controlling-time/README.md)
