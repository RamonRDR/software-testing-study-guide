# Checking a Suite with Planted Defects

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Plant small defects in a copy of the code and strengthen the tests that miss them

## Prerequisites

[What Coverage Does Not Prove](../what-coverage-misses/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

To know whether a suite notices a defect, put one there and look. That is a planted defect: a small change in a copy of the code that breaks a rule. If a test fails, the suite caught it. If everything passes, the defect survived.

A good planted defect is a mistake that a person could make: `<` in place of `<=`, a condition that disappears, a fixed value, a line removed. Plant one at a time, or you will not know which one the test noticed.

When a defect survives, ask which rule it breaks:

- The rule exists, and no test checks it. Write the test.
- Nobody promised that behavior, or the result is the same for every input. Then no test is needed.

The checker that you have used since M00 does this work with defects chosen by hand. There are tools that create the changes on their own and run the suite for each one. This is called mutation testing. It takes long, and its result needs the same reading.

## Examples

This test saves a stock, loads it and compares the products:

```python
# practice/m07/planted-defects/example/test_storage.py
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save

CABLE = Product("CAB-001", "Cabo único", quantity=10, reorder_point=4)


def test_load_returns_what_was_saved(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([CABLE]), path)
    assert load(path).products() == [CABLE]
```

To plant by hand, make a copy of the project next to the folder of the guide, and work only there:

```bash
python -c "import shutil; shutil.copytree('.', '../../planted')"
cd ../../planted
```

In the copy, open `stockroom/storage.py` and find this passage:

```python
# from stockroom/storage.py
    text = json.dumps([asdict(product) for product in stock.products()],
                      ensure_ascii=False, indent=2)
```

Change `ensure_ascii=False` to `ensure_ascii=True`, save, and run the test in the copy:

```bash
python -m pytest -q practice/m07/planted-defects/example/test_storage.py
```

## Expected results

In the copy, with the defect, the test passes:

```text
.                                                                        [100%]
1 passed in 0.03s
```

The defect survived. `load` understands both forms, so the products come back equal. But in the file, `Cabo único` became `Cabo \u00fanico`, and a person who opens it cannot read the name well. That is a rule of the project that this suite does not test:

```python
# from practice/m07/planted-defects/example/test_readable_file.py
def test_accents_are_readable_in_the_file(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([CABLE]), path)
    assert "Cabo único" in path.read_text(encoding="utf-8")
```

It is already in the same folder. In the copy, `python -m pytest -q --tb=no practice/m07/planted-defects/example` runs both tests, and the new one finds the defect:

```text
F.                                                                       [100%]
=========================== short test summary info ============================
FAILED practice/m07/planted-defects/example/test_readable_file.py::test_accents_are_readable_in_the_file
1 failed, 1 passed in 0.03s
```

Undo the change before you plant the next one. Two more, tried in the same way:

| Change in the copy | Result | Reading |
|---|---|---|
| `stock.products()` becomes `stock.products()[1:]` | Caught | The first product is lost, and the first test notices |
| `indent=2` becomes `indent=None` | Survived | Nobody promised how many spaces the file has. No test is needed |

In the original project, both tests pass:

```text
$ python -m pytest -q practice/m07/planted-defects/example
..                                                                       [100%]
2 passed in 0.02s
```

## Common errors

Planting in the original file and forgetting to undo it. Planting something that stops the import, such as a syntax error: every test fails, and you learn nothing. Writing a test for each survivor without asking which rule it breaks: tests of details make every later change harder. Using the number of caught defects as a grade: it depends on which defects you chose.

## Safety

Always work in a copy, or commit first. When you finish, return to the `stockroom` folder of the guide and delete `planted`. In a project with a real database or service, check that the copy does not use the same configuration.

## Guided activity

The checker does the same thing. Each defect is an entry in `practice/defects.json`, such as this one:

```json
{
  "file": "stockroom/storage.py",
  "description": "save writes accented letters as codes",
  "old": "ensure_ascii=False",
  "new": "ensure_ascii=True"
}
```

And this function of `practice/check.py` puts it in the copy:

```python
# from practice/check.py
def plant(source, defect):
    """Return the source with the defect, which must fit in exactly one place."""
    if source.count(defect["old"]) != 1:
        raise CheckError("the defect does not match " + target(defect)
                         + ". Restore that file and try again.")
    return source.replace(defect["old"], defect["new"])
```

Why does it require exactly one place? Now look at this suite, in `practice/m07/planted-defects/start`, for the history of alerts:

```python
# from practice/m07/planted-defects/start/test_history.py
def test_history_remembers_an_alert(history):
    assert not history.was_sent("CAB-001", FRIDAY)
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", FRIDAY)
```

And at the code that it tests:

```python
# from stockroom/database.py
    def was_sent(self, sku, day):
        """Tell whether this product had an alert on this day."""
        return self._connection.execute(
            "SELECT 1 FROM alerts WHERE sku = ? AND day = ?",
            (sku, day.isoformat())).fetchone() is not None

    def record(self, sku, day):
        """Remember the alert. Recording it twice changes nothing."""
        with self._connection:
            self._connection.execute("INSERT OR IGNORE INTO alerts VALUES (?, ?)",
                                     (sku, day.isoformat()))
```

Write down three small changes in this code that would break a promise. Plant them by hand in a copy, one at a time, and note which ones survive. Then strengthen the suite in the `start` folder of the original project, and use the checker, which has its own three defects:

```bash
python practice/check.py m07/planted-defects
```

Compare with the [answer](../answers/README.md#checking-a-suite-with-planted-defects).

## Summary

Plant one small defect in a copy, run the tests and read the survivor: either a test is missing, or nobody promised that behavior.

## Navigation

[Guide](../../../README.md) · [Previous: What Coverage Does Not Prove](../what-coverage-misses/README.md) · [Next: Flaky Tests](../flaky-tests/README.md)
