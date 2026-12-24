# practice/m10/coverage-options/test_boxes.py
from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product

MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


# python -m pytest -q --cov=stockroom.purchasing practice/m10/coverage-options
def test_full_boxes():
    assert boxes_to_order(MOUSE, target=15, box=6) == 2


# python -m pytest -q --cov=stockroom.purchasing --cov-branch practice/m10/coverage-options
def test_the_last_box_is_not_full():
    assert boxes_to_order(MOUSE, target=16, box=6) == 3


# python -m pytest -q --cov=stockroom.purchasing --cov-report=term-missing tests/test_purchasing.py

# python -m pytest -q --cov=stockroom.purchasing --cov-report= practice/m10/coverage-options
# python -m pytest -q --cov=stockroom.purchasing --cov-append tests/test_purchasing.py

# python -m pytest -q --cov=stockroom.purchasing --cov-fail-under=90 tests/test_purchasing.py

# python -m pytest -q --cov=stockroom.purchasing --no-cov tests/test_purchasing.py

# python -m coverage report --show-missing --include=stockroom/purchasing.py
