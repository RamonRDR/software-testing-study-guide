# practice/m06/reading-tracebacks/example/test_old_file.py
import json

from stockroom.storage import load


def write_old_file(path):
    """Write the products as the previous version of the program did."""
    product = {"sku": "CAB-001", "name": "USB cable", "quantity": "10", "reorder_point": 4}
    path.write_text(json.dumps([product]), encoding="utf-8")


def test_a_file_of_the_previous_version_loads(tmp_path):
    path = tmp_path / "stock.json"
    write_old_file(path)
    assert load(path).get("CAB-001").quantity == 10
