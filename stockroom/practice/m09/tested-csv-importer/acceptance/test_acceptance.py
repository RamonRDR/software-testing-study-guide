# practice/m09/tested-csv-importer/acceptance/test_acceptance.py
"""Fixed tests of the importer. Do not change them: they are the agreement."""
import pytest

from stockroom.importer import read_products
from stockroom.rules import Product

HEADER = "sku,name,quantity,reorder_point\n"
CABLE = Product("CAB-001", "Cabo único", quantity=10, reorder_point=4)


@pytest.fixture
def read(tmp_path):
    def write_and_read(text, encoding="utf-8"):
        path = tmp_path / "products.csv"
        path.write_text(text, encoding=encoding)
        return read_products(path)

    return write_and_read


@pytest.mark.parametrize("encoding", ["utf-8", "utf-8-sig"])
def test_valid_file(read, encoding):
    result = read(HEADER + "CAB-001,Cabo único,10,4\n", encoding)
    assert (result.products, result.problems) == ([CABLE], [])


def test_file_without_the_four_columns(read):
    with pytest.raises(ValueError, match="products.csv must have the columns"):
        read("sku,name\nCAB-001,USB cable\n")


@pytest.mark.parametrize(("row", "problem"), [
    ("mouse,Mouse,3,5", "line 3: sku must look like ABC-123"),
    ("MOU-001,Mouse,three,5", "line 3: quantity must be a whole number"),
    ("MOU-001,Mouse,3,", "line 3: reorder_point must be a whole number"),
    ("MOU-001,Mouse,3", "line 3: expected 4 columns"),
    ("MOU-001,Mouse,3,5,9", "line 3: expected 4 columns"),
    ("CAB-001,Other,1,0", "line 3: CAB-001 appears more than once"),
])
def test_bad_row_between_good_ones(read, row, problem):
    result = read(f"{HEADER}CAB-001,Cabo único,10,4\n{row}\nKEY-001,Keyboard,1,2\n")
    assert [product.sku for product in result.products] == ["CAB-001", "KEY-001"]
    assert result.problems == [problem]


def test_blank_lines_count_in_the_line_number(read):
    result = read(HEADER + "CAB-001,Cabo único,10,4\n\n\nmouse,Mouse,3,5\n")
    assert result.products == [CABLE]
    assert result.problems == ["line 5: sku must look like ABC-123"]
