# The Suite in CI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Read how a suite runs in CI and reproduce a CI failure locally

## Prerequisites

[Reviewing Tests](../reviewing-tests/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

CI, or continuous integration, runs the checks of a project on another computer each time somebody proposes a change. That computer is new on every run: it has only what the instructions put there.

The instructions of this guide are in [`quality.yml`](../../../.github/workflows/quality.yml), in the folder `.github/workflows` at the root of the repository. In words, they say:

- **When:** for a pull request to `main`, for each change that reaches `main`, and when somebody starts them by hand.
- **Where:** each job runs on two systems. A job is a list of steps on one computer:

```yaml
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]
```

- **First job, `quality`:** checks that need only Python 3.12, such as links and the plan of the lessons.
- **Second job, `testing-smoke`:** begins only if the first one passes. It creates a virtual environment, installs the versions of `requirements/runtime.txt`, runs the examples of the lessons, and then runs `python -m scripts.testing_smoke`. This script runs the tests of Stockroom from the first to the last and from the last to the first, and requires complete branch coverage.

When a test passes on your computer and fails in CI, one of the two has something that the other does not. Look for the difference before you change the code.

## Examples

The usual differences, and how to bring each one to your computer:

| Difference | Sign in the report | How to reproduce it |
|---|---|---|
| Order | Only the run in reverse order fails | Write the node IDs in that order |
| Environment variable | The value used is not yours, or is missing | `monkeypatch.setenv` or `monkeypatch.delenv` |
| Encoding | Only Windows fails, with strange letters or `UnicodeDecodeError` | Pass `encoding="cp1252"` |
| Line endings | Only one system fails, and there is `\r` in the values | Write the file with `newline="\r\n"` |
| Versions | A name does not exist, or a message is different | Install the lock in a new environment |

Suppose that this test fails only in the `windows-latest` job:

```python
# practice/m08/suite-in-ci/example/test_accents.py
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import save


def test_the_file_keeps_the_accents(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([Product("CAB-001", "Cabo de força", quantity=10, reorder_point=4)]), path)
    text = path.read_text()
    assert "Cabo de força" in text
```

`read_text` receives no encoding, so Python 3.12 asks the system. Linux answers UTF-8, and many Windows computers answer `cp1252`. If yours is one of them, the test already fails for you. To reproduce it anywhere, a second file writes that encoding in the call:

```python
# from practice/m08/suite-in-ci/example/test_as_on_windows.py
    text = path.read_text(encoding="cp1252")
    assert "Cabo de força" in text
```

There is also a way to search for this problem before CI finds it. With `-X warn_default_encoding`, Python warns when a text file is opened without an encoding. With `-W error::EncodingWarning`, pytest treats this warning as a failure. The option `--tb=no` hides the details.

## Expected results

On a system that uses UTF-8:

```text
$ python -m pytest -q practice/m08/suite-in-ci/example/test_accents.py
.                                                                        [100%]
1 passed in 0.02s
```

With the encoding of the other system, the failure appears:

```text
$ python -m pytest -q --tb=short practice/m08/suite-in-ci/example/test_as_on_windows.py
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________ test_the_file_keeps_the_accents ________________________
practice/m08/suite-in-ci/example/test_as_on_windows.py:11: in test_the_file_keeps_the_accents
    assert "Cabo de força" in text
E   assert 'Cabo de força' in '[\n  {\n    "sku": "CAB-001",\n    "name": "Cabo de forÃ§a",\n    "quantity": 10,\n    "reorder_point": 4\n  }\n]\n'
=========================== short test summary info ============================
FAILED practice/m08/suite-in-ci/example/test_as_on_windows.py::test_the_file_keeps_the_accents
1 failed in 0.02s
```

The bytes of the file are right. They were read with the wrong table, so `ç` became two characters:

```pycon
>>> "ç".encode("utf-8").decode("cp1252")
'Ã§'
```

The defect is in the test, and `encoding="utf-8"` corrects it on every system.

The search finds the same line, on any system:

```text
$ python -X warn_default_encoding -m pytest -q --tb=no -W error::EncodingWarning practice/m08/suite-in-ci/example/test_accents.py
F                                                                        [100%]
=========================== short test summary info ============================
FAILED practice/m08/suite-in-ci/example/test_accents.py::test_the_file_keeps_the_accents
1 failed in 0.02s
```

## Common errors

Running the CI again until it passes: a difference of environment does not go away. Marking the test to skip on Windows, which hides the defect from the people who use Windows. Correcting by trial, one commit for each guess, when the difference can be reproduced locally in a minute. Reading only the last line of the report: first look at which job and which step failed.

## Safety

The reports of a public repository can be read by anybody. Never print passwords or all the environment variables to investigate a failure.

## Guided activity

Part 1. Open `.github/workflows/quality.yml` and answer:

1. If the job `quality` fails on Windows, does `testing-smoke` run?
2. You run `python -m pytest -q tests` and everything passes. Name three things that the CI checks and this command does not.

Part 2. These tests pass on Linux, and one of them fails in the Windows job:

```python
# practice/m08/suite-in-ci/start/test_supplier_rows.py
from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


def test_a_good_row_is_imported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(HEADER + "MOU-001,Mouse,3,5\n")
    assert [p.sku for p in read_products(path).products] == ["MOU-001"]


def test_an_accent_is_kept(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(HEADER + "CAB-001,Cabo de força,10,4\n")
    assert [p.name for p in read_products(path).products] == ["Cabo de força"]
```

1. Which one, and why not the other? Add `encoding="cp1252"` to the two calls of `write_text` to reproduce the failure, and then undo the change.
2. Search for every line that depends on the system, and correct them all:

```bash
python -X warn_default_encoding -m pytest -q --tb=no -W error::EncodingWarning practice/m08/suite-in-ci/start
```

Compare with the [answer](../answers/README.md#the-suite-in-ci).

## Summary

CI is another computer with written instructions. When only it fails, find the difference, reproduce it on your computer, and correct the cause.

## Navigation

[Guide](../../../README.md) · [Previous: Reviewing Tests](../reviewing-tests/README.md) · [Next: Maintaining and Removing Tests](../test-maintenance/README.md)
