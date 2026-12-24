# practice/m11/broken-stock-files/solution/test_broken_files.py
import pytest

from stockroom.storage import load


@pytest.mark.parametrize("text", [
    pytest.param("not json", id="not json"),
    pytest.param("{}", id="not a list"),
    pytest.param('[{"sku": "CAB-001"}]', id="missing fields"),
])
def test_broken_file_is_refused_with_its_name(tmp_path, text):
    path = tmp_path / "monday.json"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ValueError, match="monday.json is not a valid stock file"):
        load(path)


def test_empty_list_is_a_valid_file(tmp_path):
    path = tmp_path / "monday.json"
    path.write_text("[]", encoding="utf-8")
    assert load(path).products() == []
