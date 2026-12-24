# practice/m06/reproducing-a-defect/solution/test_supplier_file.py
from stockroom.importer import read_products

TEXT = "sku,name,quantity,reorder_point\nCAB-001,USB cable,10,4\n"


def test_a_file_that_starts_with_the_utf_8_mark_is_imported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(TEXT, encoding="utf-8-sig")
    assert [product.sku for product in read_products(path).products] == ["CAB-001"]
