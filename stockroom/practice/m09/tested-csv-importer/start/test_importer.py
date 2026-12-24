# practice/m09/tested-csv-importer/start/test_importer.py
from stockroom.importer import read_products


def test_import(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(
        "sku,name,quantity,reorder_point\n"
        "CAB-001,USB cable,10,4\n"
        "mouse,Mouse,3,5\n",
        encoding="utf-8")
    result = read_products(path)
    assert len(result.products) == 1
    assert "sku" in result.problems[0]
