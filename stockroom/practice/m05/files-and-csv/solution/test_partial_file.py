# practice/m05/files-and-csv/solution/test_partial_file.py
from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


def test_bad_rows_are_reported_and_the_good_ones_stay(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(
        HEADER
        + "CAB-001,USB cable,10,4\n"
        + "MOU-001,Mouse,three,5\n"
        + "CAB-001,Another cable,1,0\n"
        + "KEY-001,Keyboard,1,2\n",
        encoding="utf-8")
    result = read_products(path)
    assert [product.sku for product in result.products] == ["CAB-001", "KEY-001"]
    assert result.problems == [
        "line 3: quantity must be a whole number",
        "line 4: CAB-001 appears more than once",
    ]
