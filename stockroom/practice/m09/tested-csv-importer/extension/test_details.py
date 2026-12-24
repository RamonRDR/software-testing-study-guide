# practice/m09/tested-csv-importer/extension/test_details.py
import pytest

from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


@pytest.fixture
def path(tmp_path):
    return tmp_path / "products.csv"


def test_a_name_with_a_line_break_uses_two_lines(path):
    path.write_text(HEADER + 'MOU-001,"Mouse\nwith cable",three,5\n', encoding="utf-8")
    assert read_products(path).problems == ["line 3: quantity must be a whole number"]


def test_a_refused_row_does_not_reserve_its_sku(path):
    path.write_text(HEADER + "CAB-001,USB cable,ten,4\nCAB-001,USB cable,10,4\n",
                    encoding="utf-8")
    result = read_products(path)
    assert [product.quantity for product in result.products] == [10]
    assert result.problems == ["line 2: quantity must be a whole number"]


def test_a_row_with_two_problems_reports_the_first(path):
    path.write_text(HEADER + "MOU-001,Mouse,three,five\n", encoding="utf-8")
    assert read_products(path).problems == ["line 2: quantity must be a whole number"]
