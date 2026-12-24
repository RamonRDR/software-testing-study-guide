# practice/m11/clean-machine/start/test_supplier_file.py
from pathlib import Path

from stockroom.importer import read_products

FILE = Path("practice/m11/clean-machine/start/supplier.csv")


def test_the_supplier_file_is_read():
    result = read_products(FILE)
    assert [product.sku for product in result.products] == ["CAB-001"]
    assert len(result.problems) == 1
