# practice/m03/tmp-path/start/test_storage.py
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save

MOUSE = Product("MOU-001", "Ratón óptico", quantity=8, reorder_point=5)


def test_load_returns_what_was_saved(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([MOUSE]), path)
    assert load(path).get("MOU-001").quantity == 8
