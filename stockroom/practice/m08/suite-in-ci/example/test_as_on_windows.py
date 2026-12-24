# practice/m08/suite-in-ci/example/test_as_on_windows.py
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import save


def test_the_file_keeps_the_accents(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([Product("CAB-001", "Cabo de força", quantity=10, reorder_point=4)]), path)
    text = path.read_text(encoding="cp1252")
    assert "Cabo de força" in text
