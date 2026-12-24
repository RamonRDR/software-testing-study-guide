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
