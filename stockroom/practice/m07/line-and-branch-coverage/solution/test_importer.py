# practice/m07/line-and-branch-coverage/solution/test_importer.py
import pytest

from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


@pytest.fixture
def read(tmp_path):
    """Return a function that writes the text in a file and imports it."""
    def read(text):
        path = tmp_path / "products.csv"
        path.write_text(text, encoding="utf-8")
        return read_products(path)
    return read


def test_good_row_is_imported(read):
    result = read(HEADER + "CAB-001,USB cable,10,4\n")
    assert [product.sku for product in result.products] == ["CAB-001"]


def test_quantity_must_be_a_whole_number(read):
    result = read(HEADER + "CAB-001,USB cable,ten,4\n")
    assert result.problems == ["line 2: quantity must be a whole number"]


def test_file_with_other_columns_is_refused(read):
    with pytest.raises(ValueError, match="products.csv must have the columns"):
        read("sku,name\nCAB-001,USB cable\n")


def test_repeated_sku_is_reported(read):
    result = read(HEADER + "CAB-001,USB cable,10,4\nCAB-001,Cable,1,0\n")
    assert result.problems == ["line 3: CAB-001 appears more than once"]


def test_row_with_a_missing_cell_is_reported(read):
    result = read(HEADER + "CAB-001,USB cable,10\n")
    assert result.problems == ["line 2: expected 4 columns"]
