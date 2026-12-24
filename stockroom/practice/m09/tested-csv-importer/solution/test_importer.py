# practice/m09/tested-csv-importer/solution/test_importer.py
import pytest

from stockroom.importer import read_products
from stockroom.rules import Product

HEADER = "sku,name,quantity,reorder_point\n"
CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
KEYBOARD = Product("KEY-001", "Keyboard", quantity=1, reorder_point=2)


@pytest.fixture
def path(tmp_path):
    return tmp_path / "products.csv"


def test_every_row_of_a_valid_file_becomes_a_product(path):
    path.write_text(HEADER + "CAB-001,USB cable,10,4\nKEY-001,Keyboard,1,2\n",
                    encoding="utf-8")
    result = read_products(path)
    assert result.products == [CABLE, KEYBOARD]
    assert result.problems == []


@pytest.mark.parametrize("header", [
    pytest.param("sku,name,quantity\n", id="missing column"),
    pytest.param("name,sku,quantity,reorder_point\n", id="other order"),
])
def test_a_file_with_other_columns_is_refused(path, header):
    path.write_text(header, encoding="utf-8")
    with pytest.raises(ValueError, match="products.csv must have the columns"):
        read_products(path)


@pytest.mark.parametrize(("row", "problem"), [
    pytest.param("mouse,Mouse,3,5",
                 "line 3: sku must look like ABC-123", id="rule of the product"),
    pytest.param("MOU-001,Mouse,three,5",
                 "line 3: quantity must be a whole number", id="quantity in words"),
    pytest.param("MOU-001,Mouse,3,5.5",
                 "line 3: reorder_point must be a whole number", id="fraction"),
    pytest.param("MOU-001,Mouse,3", "line 3: expected 4 columns", id="missing cell"),
    pytest.param("MOU-001,Mouse,3,5,9", "line 3: expected 4 columns", id="extra cell"),
    pytest.param("CAB-001,Other cable,1,0",
                 "line 3: CAB-001 appears more than once", id="repeated sku"),
])
def test_a_bad_row_is_reported_and_its_neighbors_stay(path, row, problem):
    path.write_text(f"{HEADER}CAB-001,USB cable,10,4\n{row}\nKEY-001,Keyboard,1,2\n",
                    encoding="utf-8")
    result = read_products(path)
    assert result.products == [CABLE, KEYBOARD]
    assert result.problems == [problem]


def test_each_bad_row_has_the_line_that_an_editor_shows(path):
    path.write_text(HEADER + "mouse,Mouse,3,5\n\nKEY-001,Keyboard,one,2\n",
                    encoding="utf-8")
    assert read_products(path).problems == [
        "line 2: sku must look like ABC-123",
        "line 4: quantity must be a whole number",
    ]
