# practice/m08/suite-in-ci/start/test_supplier_rows.py
from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


def test_a_good_row_is_imported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(HEADER + "MOU-001,Mouse,3,5\n")
    assert [p.sku for p in read_products(path).products] == ["MOU-001"]


def test_an_accent_is_kept(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(HEADER + "CAB-001,Cabo de força,10,4\n")
    assert [p.name for p in read_products(path).products] == ["Cabo de força"]
