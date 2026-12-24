# practice/m04/dependencies-as-parameters/example/test_cost.py
from stockroom.rules import Product

PRICES = {"CAB-001": 3, "MOU-001": 12}


def restock_cost(product, amount, price_of):
    """Return what amount units cost. price_of receives the SKU."""
    return amount * price_of(product.sku)


def test_cost_multiplies_the_price_by_the_amount():
    mouse = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
    assert restock_cost(mouse, 10, PRICES.get) == 120
