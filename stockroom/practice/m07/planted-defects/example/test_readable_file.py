# practice/m07/planted-defects/example/test_readable_file.py
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import save

CABLE = Product("CAB-001", "Cabo único", quantity=10, reorder_point=4)


def test_accents_are_readable_in_the_file(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([CABLE]), path)
    assert "Cabo único" in path.read_text(encoding="utf-8")
