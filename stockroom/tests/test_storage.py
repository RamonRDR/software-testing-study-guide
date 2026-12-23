import pytest

from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save


def test_load_returns_what_was_saved(tmp_path):
    products = [Product("CAB-001", "Cabo de 1 metro, preço único", quantity=10, reorder_point=4)]
    path = tmp_path / "stock.json"
    save(Stock(products), path)
    assert load(path).products() == products


def test_accents_are_readable_in_the_file(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([Product("CAB-001", "Cabo único", quantity=10, reorder_point=4)]), path)
    assert "Cabo único" in path.read_text(encoding="utf-8")


def test_save_replaces_the_file(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("old content", encoding="utf-8")
    save(Stock(), path)
    assert path.read_text(encoding="utf-8") == "[]\n"


@pytest.mark.parametrize("text", [
    "", "not json", "3", "{}", '""', '[{"sku": "CAB-001"}]',
    '[{"sku": "CAB-001", "name": "USB cable", "quantity": -1, "reorder_point": 4}]'])
def test_invalid_file(tmp_path, text):
    path = tmp_path / "stock.json"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ValueError, match="stock.json is not a valid stock file"):
        load(path)


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load(tmp_path / "stock.json")
