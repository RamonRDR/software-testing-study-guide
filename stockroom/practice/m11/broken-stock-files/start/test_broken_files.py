# practice/m11/broken-stock-files/start/test_broken_files.py
import pytest

from stockroom.storage import load


def test_text_that_is_not_json_is_refused(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("not json", encoding="utf-8")
    with pytest.raises(ValueError):
        load(path)
