# Logs and Captured Output

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use captured output and logs as evidence, and test the log records that matter

## Prerequisites

[Debugging with pdb](../debugging-with-pdb/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

While a test runs, pytest keeps what the code prints and what it writes in the log. If the test passes, you see nothing. If it fails, the report shows both, in the sections "Captured stdout call" and "Captured log call". They are evidence of what happened before the failure.

A `print` that you add to investigate is temporary. A log is part of the program: each record has a level, such as `INFO` or `ERROR`, the name of the part that wrote it and a message. Whoever takes care of the program reads the log when no test is running.

Most records do not need a test. Test a record when somebody depends on it, which happens above all when the log is the only sign of a problem. This is the case in `notify`. It returns an empty list when there is nothing to send, and also when the message could not be sent:

```python
# from stockroom/alerts.py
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

Only the log tells the two situations apart.

## Examples

In this test the mail server is always down. The expectation is wrong on purpose, so that you can see the evidence:

```python
# from practice/m06/logs-and-captured-output/example/test_alert_evidence.py
def send(subject, text):
    print(f"calling the mail server: {subject}")
    raise ConnectionRefusedError("server is down")


def test_a_low_product_is_sent():
    skus = notify(make_stock(), send, FakeHistory(), FRIDAY)
    # Wrong on purpose: send always fails, and the lesson uses this failure.
    assert skus == ["MOU-001"]
```

The second test checks a record. `caplog` is a fixture of pytest that collects the log records. `caplog.records` is the list, `levelno` is the level, and `getMessage()` returns the complete text:

```python
# from practice/m06/logs-and-captured-output/example/test_alert_log.py
def test_a_sent_alert_is_logged(caplog):
    caplog.set_level(logging.INFO)
    notify(make_stock(), lambda subject, text: None, FakeHistory(), FRIDAY)
    [record] = caplog.records
    assert record.levelno == logging.INFO
    assert "MOU-001" in record.getMessage()
```

`notify` writes this record with the level `INFO`. By default, Python ignores the levels below `WARNING`, so the test asks for `INFO` with `caplog.set_level`.

```bash
python -m pytest -q practice/m06/logs-and-captured-output/example/test_alert_evidence.py
python -m pytest -q practice/m06/logs-and-captured-output/example/test_alert_log.py
```

## Expected results

```text
$ python -m pytest -q practice/m06/logs-and-captured-output/example/test_alert_evidence.py
F                                                                        [100%]
=================================== FAILURES ===================================
__________________________ test_a_low_product_is_sent __________________________

    def test_a_low_product_is_sent():
        skus = notify(make_stock(), send, FakeHistory(), FRIDAY)
        # Wrong on purpose: send always fails, and the lesson uses this failure.
>       assert skus == ["MOU-001"]
E       AssertionError: assert [] == ['MOU-001']
E         
E         Right contains one more item: 'MOU-001'
E         Use -v to get more diff

practice/m06/logs-and-captured-output/example/test_alert_evidence.py:34: AssertionError
----------------------------- Captured stdout call -----------------------------
calling the mail server: Products to restock: 1
------------------------------ Captured log call -------------------------------
ERROR    stockroom.alerts:alerts.py:23 alert not sent for MOU-001: server is down
=========================== short test summary info ============================
FAILED practice/m06/logs-and-captured-output/example/test_alert_evidence.py::test_a_low_product_is_sent
1 failed in 0.02s
```

The `assert` only says that the list is empty. The captured output says that the server was called, so there was a product to send. The log says why it did not work: "server is down".

```text
$ python -m pytest -q practice/m06/logs-and-captured-output/example/test_alert_log.py
.                                                                        [100%]
1 passed in 0.01s
```

`[record] = caplog.records` also checks something: it fails if there is no record or more than one.

## Common errors

Leaving a `print` in the code after the investigation. Expecting an `INFO` record without `caplog.set_level`: the list comes empty. Comparing the complete text of a message: a small change in the wording would break the test, so check the level and the data that somebody needs.

## Safety

A log is kept for a long time and read by many people. Do not write passwords or personal data in it, and do not print them to investigate either, because the report of a failed test shows them.

## Guided activity

This test passes, but it checks only the returned value:

```python
# from practice/m06/logs-and-captured-output/start/test_failed_alert.py
def broken_send(subject, text):
    raise ConnectionRefusedError("server is down")


def test_a_failed_alert_returns_no_sku():
    assert notify(make_stock(), broken_send, FakeHistory(), FRIDAY) == []
```

```bash
python practice/check.py m06/logs-and-captured-output
```

Three defects are missed. Write one more test, for the log of an alert that failed. Decide what a person needs to find there: how serious the record must be, which product it names and what else. Does this test need `caplog.set_level`? Compare with the [answer](../answers/README.md#logs-and-captured-output).

## Summary

When a test fails, read the captured output and the log before you change the code. When a record is the only sign of a problem, test its level and its data.

## Navigation

[Guide](../../../README.md) · [Previous: Debugging with pdb](../debugging-with-pdb/README.md) · [Next: Reproducing a Defect](../reproducing-a-defect/README.md)
