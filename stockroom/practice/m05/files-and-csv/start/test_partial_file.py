# practice/m05/files-and-csv/start/test_partial_file.py
from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


def test_bad_row_is_reported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(
        HEADER
        + "CAB-001,USB cable,10,4\n"
        + "MOU-001,Mouse,three,5\n",
        encoding="utf-8")
    result = read_products(path)
    assert len(result.products) == 1
    assert len(result.problems) == 1
