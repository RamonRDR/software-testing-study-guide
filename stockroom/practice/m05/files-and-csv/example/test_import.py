# practice/m05/files-and-csv/example/test_import.py
import pytest

from stockroom.importer import read_products
from stockroom.rules import Product

HEADER = "sku,name,quantity,reorder_point\n"


@pytest.fixture
def csv_file(tmp_path):
    return tmp_path / "products.csv"


def test_valid_file(csv_file):
    csv_file.write_text(HEADER + "CAB-001,USB cable,10,4\n", encoding="utf-8")
    result = read_products(csv_file)
    assert result.products == [Product("CAB-001", "USB cable", quantity=10, reorder_point=4)]
    assert result.problems == []


def test_file_with_missing_columns_is_refused(csv_file):
    csv_file.write_text("sku,name\nCAB-001,USB cable\n", encoding="utf-8")
    with pytest.raises(ValueError, match="products.csv must have the columns"):
        read_products(csv_file)


def test_row_with_a_bad_quantity_is_reported(csv_file):
    csv_file.write_text(HEADER + "MOU-001,Mouse,three,5\n", encoding="utf-8")
    result = read_products(csv_file)
    assert result.products == []
    assert result.problems == ["line 2: quantity must be a whole number"]
