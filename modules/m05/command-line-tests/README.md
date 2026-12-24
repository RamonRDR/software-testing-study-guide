# Testing a Command Line

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Check the output, the error stream and the exit code of a command

## Prerequisites

[Transactions and Constraints](../transactions-and-constraints/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A command gives three results, and other programs depend on each of them:

- The output, or stdout: the text that was asked for. It may be saved to a file or passed to another program.
- The error stream, or stderr: messages about problems, kept apart from the output.
- The exit code: a number, where 0 means success and any other means that something went wrong. A script reads this number, not the text.

A good command line has little code around one function. In Stockroom, `main(arguments)` receives a list of texts, prints and returns the exit code. A test can call it like any other function. `capsys` is a fixture of pytest that captures what is printed: `capsys.readouterr()` returns an object with `out` and `err`.

A test in the same process is fast, but it does not go through the small file that starts the program:

```python
# from stockroom/__main__.py
from stockroom.cli import main

raise SystemExit(main())
```

For that part, one test that starts a real process is enough.

## Examples

The first file calls `main` directly:

```python
# practice/m05/command-line-tests/example/test_in_process.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.cli import main
from stockroom.database import SqliteStock
from stockroom.rules import Product


@pytest.fixture
def db(tmp_path):
    path = str(tmp_path / "stock.db")
    with closing(sqlite3.connect(path)) as connection:
        SqliteStock(connection).add(
            Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    return path


def test_receive_shows_the_new_quantity(db, capsys):
    code = main(["--db", db, "receive", "CAB-001", "5"])
    captured = capsys.readouterr()
    assert captured.out == "CAB-001 now has 15 units\n"
    assert captured.err == ""
    assert code == 0
```

The second starts a new Python with `subprocess.run`. `sys.executable` is the path of the Python that is running the tests, so the new process has the same packages. `python -m stockroom` finds the project because the terminal is in the `stockroom` folder:

```python
# practice/m05/command-line-tests/example/test_process.py
import subprocess
import sys


def test_list_of_an_empty_stock(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), "list"],
        capture_output=True, text=True, encoding="utf-8")
    assert (result.returncode, result.stdout, result.stderr) == (0, "", "")
```

```bash
python -m pytest -q practice/m05/command-line-tests/example
```

## Expected results

```text
$ python -m pytest -q practice/m05/command-line-tests/example
..                                                                       [100%]
2 passed in 0.09s
```

The first test compares the three results separately. In the second, `returncode` is the exit code that the operating system received.

## Common errors

Joining the output and the errors in one text: the test does not notice when a message goes to the wrong place. Checking the message and forgetting the code: a script would continue as if nothing had happened. Writing `"python"` instead of `sys.executable`: it may be another Python, without the packages. Calling `main` with arguments that `argparse`, the Python module that reads them, does not accept, such as `many` as an amount: it raises `SystemExit` with the code 2, so use `pytest.raises(SystemExit)`.

## Safety

Pass the command as a list, as in the example, and not as one text for a shell. Always give `--db` a path inside `tmp_path`, so that a test never changes your stock.

## Guided activity

This test checks a refused command:

```python
# practice/m05/command-line-tests/start/test_refused_command.py
from stockroom.cli import main


def test_unknown_product_is_refused(tmp_path, capsys):
    main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"])
    captured = capsys.readouterr()
    assert "KEY-001 is not in the stock" in captured.out + captured.err
```

Run the checker:

```bash
python practice/check.py m05/command-line-tests
```

The first two defects are in `main`: the error goes to the output, and the code is 0. Correct the test to find both. The third one is in the file that starts the program, and `main` still returns the right number. Add a second test to find it. Compare with the [answer](../answers/README.md#testing-a-command-line).

## Summary

Check the output, the error stream and the exit code, each one separately. Call `main` for almost every case, and start a real process once to test the start of the program.

## Navigation

[Guide](../../../README.md) · [Previous: Transactions and Constraints](../transactions-and-constraints/README.md) · [Next: Testing a Small API](../api-tests/README.md)
