# Setup and Cleanup with yield

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Release a resource after the test, even when the test fails

## Prerequisites

[Your First Fixture](../first-fixture/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Some preparations take something that must be given back: an open file, a connection, a device. Giving it back is called cleanup.

Cleanup written as the last line of a test does not run when an `assert` before it fails. The resource stays taken, and the next test fails for a reason that has nothing to do with it.

In a fixture, replace `return` with `yield`. The lines before `yield` prepare, `yield` hands the value to the test, and the lines after it clean up. pytest runs them when the test ends, whether it passed or failed.

## Examples

The stockroom of this example has a single barcode scanner. Opening it twice without closing it is an error. The first test has a wrong expectation on purpose:

```python
# practice/m03/setup-and-cleanup/example/test_close_in_test.py
class Scanner:
    """The only barcode scanner of the stockroom: one user at a time."""

    in_use = False

    def open(self):
        if Scanner.in_use:
            raise RuntimeError("the scanner is in use")
        Scanner.in_use = True

    def close(self):
        Scanner.in_use = False

    def read(self, label):
        return label.strip().upper()


def test_read_removes_spaces():
    scanner = Scanner()
    scanner.open()
    code = scanner.read(" CAB-001 ")
    # Wrong on purpose: the lesson uses this failure.
    assert len(code) == 8
    scanner.close()


def test_read_uses_capital_letters():
    scanner = Scanner()
    scanner.open()
    assert scanner.read("cab-001") == "CAB-001"
    scanner.close()
```

The second file has the same class and the same checks, but a fixture opens and closes the scanner:

```python
# from practice/m03/setup-and-cleanup/example/test_close_in_fixture.py
@pytest.fixture
def scanner():
    device = Scanner()
    device.open()
    yield device
    device.close()


def test_read_removes_spaces(scanner):
    code = scanner.read(" CAB-001 ")
    # Wrong on purpose: the lesson uses this failure.
    assert len(code) == 8


def test_read_uses_capital_letters(scanner):
    assert scanner.read("cab-001") == "CAB-001"
```

```bash
python -m pytest -q --tb=short practice/m03/setup-and-cleanup/example/test_close_in_test.py
python -m pytest -q --tb=short practice/m03/setup-and-cleanup/example/test_close_in_fixture.py
```

## Expected results

In the first file, both tests fail. Only the first has a wrong expectation; the second found the scanner still open:

```text
$ python -m pytest -q --tb=short practice/m03/setup-and-cleanup/example/test_close_in_test.py
FF                                                                       [100%]
=================================== FAILURES ===================================
___________________________ test_read_removes_spaces ___________________________
practice/m03/setup-and-cleanup/example/test_close_in_test.py:24: in test_read_removes_spaces
    assert len(code) == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = len('CAB-001')
________________________ test_read_uses_capital_letters ________________________
practice/m03/setup-and-cleanup/example/test_close_in_test.py:30: in test_read_uses_capital_letters
    scanner.open()
practice/m03/setup-and-cleanup/example/test_close_in_test.py:9: in open
    raise RuntimeError("the scanner is in use")
E   RuntimeError: the scanner is in use
=========================== short test summary info ============================
FAILED practice/m03/setup-and-cleanup/example/test_close_in_test.py::test_read_removes_spaces
FAILED practice/m03/setup-and-cleanup/example/test_close_in_test.py::test_read_uses_capital_letters
2 failed in 0.02s
```

In the second file, the first test fails in the same way, but the fixture closes the scanner after the failure, and the second test passes:

```text
$ python -m pytest -q --tb=short practice/m03/setup-and-cleanup/example/test_close_in_fixture.py
F.                                                                       [100%]
=================================== FAILURES ===================================
___________________________ test_read_removes_spaces ___________________________
practice/m03/setup-and-cleanup/example/test_close_in_fixture.py:33: in test_read_removes_spaces
    assert len(code) == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = len('CAB-001')
=========================== short test summary info ============================
FAILED practice/m03/setup-and-cleanup/example/test_close_in_fixture.py::test_read_removes_spaces
1 failed, 1 passed in 0.02s
```

One problem now gives one failure, and you do not waste time on the other.

## Common errors

Leaving `return` in the fixture and writing the cleanup after it: those lines never run. Doing several things before `yield`: if the preparation itself fails, the code after `yield` does not run, so take one resource per fixture. Using `yield` when there is nothing to give back: a `Stock` in memory only needs `return`.

## Safety

Clean up only what the fixture created. A cleanup that deletes a folder with a fixed name can delete work that was there before the test.

## Guided activity

The folder `practice/m03/setup-and-cleanup/start` has two tests that read a product with the scanner. Both are correct, but one of them ends with an ERROR because of this fixture:

```python
# from practice/m03/setup-and-cleanup/start/test_scanner.py
@pytest.fixture
def scanner():
    device = Scanner()
    device.open()
    return device
```

See the problem:

```bash
python -m pytest -q --tb=short practice/m03/setup-and-cleanup/start
```

Change only the fixture `scanner` so that it closes the device after each test, and run the checker:

```bash
python practice/check.py m03/setup-and-cleanup
```

Then prove that the cleanup survives a failure: change `== 15` to `== 16`, run the tests again, and count the failures. Undo that change at the end. Compare with the [answer](../answers/README.md#setup-and-cleanup-with-yield).

## Summary

What a fixture takes before `yield`, it gives back after `yield`, even when the test fails. That way a failure does not spread to the next test.

## Navigation

[Guide](../../../README.md) · [Previous: Your First Fixture](../first-fixture/README.md) · [Next: Fixture Scope](../fixture-scope/README.md)
