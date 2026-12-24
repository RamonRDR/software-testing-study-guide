# practice/m09/validation-negative-cases/extension/test_saved_file.py
import pytest

from stockroom.storage import load

PRODUCT = '[{"sku": "CAB-001", "name": "USB cable", "quantity": %s, "reorder_point": 4}]'


@pytest.fixture
def path(tmp_path):
    return tmp_path / "stock.json"


def test_a_saved_product_with_a_negative_quantity_is_refused(path):
    path.write_text(PRODUCT % "-1", encoding="utf-8")
    with pytest.raises(ValueError, match="stock.json is not a valid stock file"):
        load(path)


def test_the_same_file_with_a_valid_quantity_is_loaded(path):
    path.write_text(PRODUCT % "0", encoding="utf-8")
    assert load(path).get("CAB-001").quantity == 0
