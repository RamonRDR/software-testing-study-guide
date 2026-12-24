import pytest

from stockroom.importer import read_products
from stockroom.rules import Product

HEADER = "sku,name,quantity,reorder_point\n"
CABLE = Product("CAB-001", "Cabo único", quantity=10, reorder_point=4)


def write(folder, text, encoding="utf-8"):
    path = folder / "products.csv"
    path.write_text(text, encoding=encoding)
    return path


@pytest.mark.parametrize("encoding", ["utf-8", "utf-8-sig"])
def test_valid_file(tmp_path, encoding):
    result = read_products(write(tmp_path, HEADER + "CAB-001,Cabo único,10,4\n", encoding))
    assert result.products == [CABLE]
    assert result.problems == []


@pytest.mark.parametrize(("row", "problem"), [
    ("cab-001,USB cable,10,4", "line 3: sku must look like ABC-123"),
    ("MOU-001,Mouse,three,5", "line 3: quantity must be a whole number"),
    ("MOU-001,Mouse,3,5.5", "line 3: reorder_point must be a whole number"),
    ("MOU-001,Mouse,-1,5", "line 3: quantity must be at least 0"),
    ("MOU-001,Mouse,3", "line 3: expected 4 columns"),
    ("MOU-001,Mouse,3,5,extra", "line 3: expected 4 columns"),
    ("CAB-001,Another cable,1,0", "line 3: CAB-001 appears more than once"),
])
def test_a_bad_row_is_reported_and_the_others_stay(tmp_path, row, problem):
    text = f"{HEADER}CAB-001,Cabo único,10,4\n{row}\nKEY-001,Keyboard,1,2\n"
    result = read_products(write(tmp_path, text))
    assert [product.sku for product in result.products] == ["CAB-001", "KEY-001"]
    assert result.problems == [problem]


@pytest.mark.parametrize("text", ["", "sku,name\nCAB-001,USB cable\n"])
def test_wrong_columns(tmp_path, text):
    with pytest.raises(ValueError, match="products.csv must have the columns sku, name"):
        read_products(write(tmp_path, text))
