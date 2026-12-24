# Regression Tests

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write a test that fails before the fix and passes after it

## Prerequisites

[Reducing the Failing Case](../reducing-the-case/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A regression is something that worked and stopped working after a change. A corrected defect can also come back, for example when somebody simplifies the code without knowing why it was written that way. A regression test stays in the suite to notice this.

Write it in this order:

1. Write the test from the reduced case, before you touch the code.
2. Run it and see it fail, for the reason in the report.
3. Correct the code.
4. Run it again and see it pass, together with the rest of the suite.

Step 2 is the one that people skip. A test written after the correction has never failed, so it may not detect the defect at all.

Give the test the name of the rule, and not the number of the report. In a year, the number will say nothing.

## Examples

This is the delivery rule of the lesson on reproducing a defect. The first test already existed, and the second reproduces the report of the order placed on a Thursday:

```python
# practice/m06/regression-tests/example/test_before_the_fix.py
from datetime import date, timedelta


def delivery_day(today):
    """Two days after the order. A weekend moves it to Monday."""
    day = today + timedelta(days=2)
    if day.weekday() > 5:
        day += timedelta(days=1)
    return day


def test_order_on_friday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 15)) == date(2027, 1, 18)


def test_order_on_thursday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 14)) == date(2027, 1, 18)
```

This is the corrected function. `test_after_the_fix.py` contains it with the same two tests:

```python
# from practice/m06/regression-tests/example/test_after_the_fix.py
def delivery_day(today):
    """Two days after the order. A weekend moves it to Monday."""
    day = today + timedelta(days=2)
    while day.weekday() >= 5:
        day += timedelta(days=1)
    return day
```

```bash
python -m pytest -q --tb=short practice/m06/regression-tests/example/test_before_the_fix.py
python -m pytest -q practice/m06/regression-tests/example/test_after_the_fix.py
```

## Expected results

Before the correction, the new test fails for the reason in the report, a delivery on Saturday, 16 January:

```text
$ python -m pytest -q --tb=short practice/m06/regression-tests/example/test_before_the_fix.py
.F                                                                       [100%]
=================================== FAILURES ===================================
___________________ test_order_on_thursday_arrives_on_monday ___________________
practice/m06/regression-tests/example/test_before_the_fix.py:18: in test_order_on_thursday_arrives_on_monday
    assert delivery_day(date(2027, 1, 14)) == date(2027, 1, 18)
E   assert datetime.date(2027, 1, 16) == datetime.date(2027, 1, 18)
E    +  where datetime.date(2027, 1, 16) = delivery_day(datetime.date(2027, 1, 14))
E    +    where datetime.date(2027, 1, 14) = date(2027, 1, 14)
E    +  and   datetime.date(2027, 1, 18) = date(2027, 1, 18)
=========================== short test summary info ============================
FAILED practice/m06/regression-tests/example/test_before_the_fix.py::test_order_on_thursday_arrives_on_monday
1 failed, 1 passed in 0.02s
```

After it, both pass:

```text
$ python -m pytest -q practice/m06/regression-tests/example/test_after_the_fix.py
..                                                                       [100%]
2 passed in 0.02s
```

The first test still matters. A correction that adds two days to every weekend would solve Saturday and break Sunday, and the order of Friday would notice.

## Common errors

Writing the correction first and trusting a test that was always green. Changing the test together with the code until both agree. Copying the complete case from the report when the reduced one shows the same rule. Deleting the test after some time because "that was corrected long ago": this is exactly when it is useful.

## Safety

Do not write names of customers, links to private reports or real data in the test or in its name. The rule is enough to explain it.

## Guided activity

Two old reports about the alerts were corrected in Stockroom:

1. "The keyboard was low on Friday and I got the alert. On Saturday it was still low, and there was no alert."
2. "The mail server was down when the alert was sent. It came back on the same day, but the alert never arrived."

Somebody wrote one test for each report after the correction, and never saw them fail:

```python
# from practice/m06/regression-tests/start/test_alert_reports.py
@pytest.fixture
def history():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteHistory(connection)


def make_stock():
    return Stock([Product("KEY-001", "Keyboard", quantity=1, reorder_point=2)])


def working_send(subject, text):
    pass


def broken_send(subject, text):
    raise ConnectionRefusedError("server is down")


def test_report_1_no_alert_on_the_next_day(history):
    assert notify(make_stock(), working_send, history, FRIDAY) == ["KEY-001"]


def test_report_2_no_alert_after_the_server_came_back(history):
    assert notify(make_stock(), broken_send, history, FRIDAY) == []
```

```bash
python practice/check.py m06/regression-tests
```

The checker brings back the two defects, and both are missed. Each test stops before the step in which the defect appears. Complete them and give them the name of the rule. Then see each defect make the right test fail:

```bash
python practice/check.py m06/regression-tests --show history-ignores-day
python practice/check.py m06/regression-tests --show alert-recorded-before-sending
```

Compare with the [answer](../answers/README.md#regression-tests).

## Summary

See the test fail before the correction and pass after it. Keep it in the suite with the name of the rule, so that the defect does not come back in silence.

## Navigation

[Guide](../../../README.md) · [Previous: Reducing the Failing Case](../reducing-the-case/README.md) · [Next: Finding the Commit with git bisect](../bisecting-history/README.md)
