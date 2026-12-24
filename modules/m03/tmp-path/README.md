# Temporary Files with tmp_path

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Test code that reads and writes files without touching real data

## Prerequisites

[Sharing Fixtures with conftest.py](../conftest/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A test that writes to a fixed place, such as `stock.json` in the current folder, can replace a real file. It also leaves the file behind, and the next run no longer starts from zero.

pytest already offers a fixture for this: `tmp_path`. It gives each test a new, empty folder, as a `Path` object from the Python standard library. With `tmp_path / "stock.json"` you get the path of a file inside it.

For this to work, the code must accept the path as an argument. In Stockroom, `save(stock, path)` writes a stock to a JSON file, and `load(path)` reads it back.

## Examples

```python
# practice/m03/tmp-path/example/test_files.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save


def test_save_replaces_the_file(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("old content", encoding="utf-8")
    save(Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)]), path)
    assert load(path).get("CAB-001").quantity == 10


def test_load_refuses_a_broken_file(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("not json", encoding="utf-8")
    with pytest.raises(ValueError, match="stock.json is not a valid stock file"):
        load(path)


def test_each_test_starts_with_an_empty_folder(tmp_path):
    assert list(tmp_path.iterdir()) == []
```

The first two tests use the same file name, and neither sees the file of the other. To test an invalid file, write its text yourself: this shows in the test what is wrong with it.

```bash
python -m pytest -q practice/m03/tmp-path/example
```

## Expected results

```text
$ python -m pytest -q practice/m03/tmp-path/example
...                                                                      [100%]
3 passed in 0.02s
```

The third test confirms that its folder is empty, although two tests have already written files.

## Common errors

Checking only that the file exists: an empty file would also pass. Comparing only what `load` returns: if `save` and `load` make the same mistake, or if one undoes what the other did, the file can be wrong and the test still passes. Leaving out `encoding="utf-8"` when reading or writing text: the result may then depend on the system. Building the path with text and slashes: `tmp_path / "name"` works on every system.

## Safety

By default, pytest keeps the temporary folders of the last three runs, so that you can look at a file after a failure. That is one more reason not to put real data in a test. Do not point the option `--basetemp` to a folder with your files: pytest deletes that folder before it starts.

## Guided activity

This test compares only the quantity:

```python
# practice/m03/tmp-path/start/test_storage.py
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save

MOUSE = Product("MOU-001", "Ratón óptico", quantity=8, reorder_point=5)


def test_load_returns_what_was_saved(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([MOUSE]), path)
    assert load(path).get("MOU-001").quantity == 8
```

The checker shows two defects that it misses. In one, `save` always writes 0 as the reorder point. In the other, it writes accented letters as codes, and the file becomes hard for a person to read:

```bash
python practice/check.py m03/tmp-path
```

Change the test so that it compares the whole product, and add a second test for the accents. Why can `load` not help you to find the second defect? Compare with the [answer](../answers/README.md#temporary-files-with-tmp_path).

## Summary

`tmp_path` gives each test its own empty folder. Pass the path to the code, compare all the data, and read the file itself when its content is part of the rule.

## Navigation

[Guide](../../../README.md) · [Previous: Sharing Fixtures with conftest.py](../conftest/README.md) · [Next: Data Factories](../data-factories/README.md)
