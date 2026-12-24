# practice/m06/reproducing-a-defect/start/test_supplier_file.py
from stockroom.importer import read_products

TEXT = "sku,name,quantity,reorder_point\nCAB-001,USB cable,10,4\n"


def test_the_file_of_the_supplier_is_imported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(TEXT, encoding="utf-8")
    assert [product.sku for product in read_products(path).products] == ["CAB-001"]
