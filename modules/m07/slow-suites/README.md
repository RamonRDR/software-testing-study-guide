# Slow Suites

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Measure the slowest tests and reduce time without losing protection

## Prerequisites

[Order-Dependent Tests](../order-dependence/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A slow suite runs less often, and a defect found later costs more. But a guess about what is slow is often wrong, so measure first. The option `--durations=3` lists the three slowest steps, and says whether the time went into the test (`call`), its preparation (`setup`) or its cleanup (`teardown`).

Usually a few tests take most of the time. For each one, ask what it is waiting for:

- **A real pause.** Pass the wait in as a parameter, and check it instead of living through it.
- **A process, a file or a database** that the rule does not need. Test the rule at a lower level, and keep one test of the real connection.
- **An expensive preparation repeated for each test.** A wider fixture scope helps when nothing changes it, as in M03.

Deleting or skipping a test is also fast, but then a defect can pass. After each change, check that the suite still finds the same defects.

## Examples

`send_with_retries` waits between the attempts. Two of the tests below check the same rule: one waits for real, and the other passes a function that only notes the pauses:

```python
# practice/m07/slow-suites/example/test_retries.py
import time

import pytest


def send_with_retries(send, wait=time.sleep):
    """Try to send three times, with a pause between the attempts."""
    for pause in (0.05, 0.1):
        try:
            return send()
        except OSError:
            wait(pause)
    return send()


def broken_send():
    raise ConnectionRefusedError("server is down")


def test_gives_up_after_three_attempts_slow():
    with pytest.raises(ConnectionRefusedError):
        send_with_retries(broken_send)


def test_gives_up_after_three_attempts_fast():
    pauses = []
    with pytest.raises(ConnectionRefusedError):
        send_with_retries(broken_send, wait=pauses.append)
    assert pauses == [0.05, 0.1]


def test_sends_once_when_the_server_works():
    assert send_with_retries(lambda: "sent") == "sent"
```

```bash
python -m pytest -q --durations=3 practice/m07/slow-suites/example
```

## Expected results

This is the output of one run. The times change on each computer, so compare the proportion and not the numbers:

```text
...                                                                      [100%]
============================= slowest 3 durations ==============================
0.15s call     practice/m07/slow-suites/example/test_retries.py::test_gives_up_after_three_attempts_slow

(2 durations < 0.005s hidden.  Use -vv to show these durations.)
3 passed in 0.17s
```

One test takes almost all the time. The other two are below 0.005 seconds, and pytest hides them. The fast version of the same test is also stronger: it checks how long the pauses are, and the slow one only lives through them. Here the slow one can be removed.

Without the option, the result is the usual one:

```text
$ python -m pytest -q practice/m07/slow-suites/example
...                                                                      [100%]
3 passed in 0.16s
```

## Common errors

Improving a test of 0.01 seconds because it is easy, when another takes two seconds. Replacing everything with doubles: the suite is fast, and nobody checks that the real parts fit together. Widening the scope of a fixture that the tests change: you gain time and an order dependence. Measuring only once: the first run may include work that the next ones do not repeat.

## Safety

Before you replace a process or a database, find out which defect only the real one shows. Do that check with the slow version still there, so that you can compare.

## Guided activity

Someone thought that this suite was slow and skipped two tests. Each one starts a new Python process:

```python
# from practice/m07/slow-suites/start/test_refusals.py
@pytest.fixture
def run(tmp_path):
    """Run a command in a new process. Return its code, output and errors."""
    def run(*arguments):
        result = subprocess.run(
            [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), *arguments],
            capture_output=True, text=True, encoding="utf-8", timeout=30)
        return result.returncode, result.stdout, result.stderr
    return run


def test_list_of_an_empty_stock(run):
    assert run("list") == (0, "", "")


@pytest.mark.skip(reason="slow")
def test_remove_refuses_an_unknown_product(run):
    assert run("remove", "KEY-001", "1") == (1, "", "error: KEY-001 is not in the stock\n")


@pytest.mark.skip(reason="slow")
def test_receive_refuses_an_unknown_product(run):
    assert run("receive", "KEY-001", "1") == (1, "", "error: KEY-001 is not in the stock\n")
```

Measure it, and then run the checker, which does not accept skipped tests:

```bash
python -m pytest -q --durations=3 practice/m07/slow-suites/start
python practice/check.py m07/slow-suites
```

Bring back the two tests and reduce the number of processes. `main`, from `stockroom.cli`, runs a command in the current process and returns its exit code, and `capsys` reads what it printed. The checker plants three defects. If you use only `main`, one of them survives: which one, and why? Finish with all three found, and with a single process started. Compare with the [answer](../answers/README.md#slow-suites).

## Summary

Measure, start with the slowest, remove the wait or the level that the rule does not need, and keep one test of the real connection. The proof is a shorter time with the same defects found.

## Navigation

[Guide](../../../README.md) · [Previous: Order-Dependent Tests](../order-dependence/README.md) · [Next: Judging the Health of a Suite](../suite-health/README.md)
