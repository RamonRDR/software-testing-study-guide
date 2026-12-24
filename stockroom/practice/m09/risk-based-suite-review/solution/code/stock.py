# practice/m09/risk-based-suite-review/solution/code/stock.py
"""The products of the stockroom. Unlike the rules, a Stock changes in place."""
from stockroom.rules import needs_restock, receive, remove


class UnknownProduct(Exception):
    """No product has this SKU."""


class Stock:
    def __init__(self, products=()):
        self._by_sku = {}
        for product in products:
            self.add(product)

    def add(self, product):
        """Add a new product. Each SKU appears only once."""
        if product.sku in self._by_sku:
            raise ValueError(f"{product.sku} is already in the stock")
        self._by_sku[product.sku] = product

    def get(self, sku):
        """Return the product with this SKU."""
        if sku not in self._by_sku:
            raise UnknownProduct(f"{sku} is not in the stock")
        return self._by_sku[sku]

    def products(self):
        """Return the products in SKU order."""
        return sorted(self._by_sku.values(), key=lambda product: product.sku)

    def receive(self, sku, amount):
        """Add units to one product."""
        self._by_sku[sku] = receive(self.get(sku), amount)

    def remove(self, sku, amount):
        """Take units from one product."""
        self.remove_all({sku: amount})

    def remove_all(self, amounts):
        """Take units from several products, all of them or none.

        amounts maps each SKU to the units to take.
        """
        changed = [remove(self.get(sku), amount) for sku, amount in amounts.items()]
        for product in changed:
            self._by_sku[product.sku] = product

    def to_restock(self):
        """Return the SKUs that need restock, in order."""
        return [product.sku for product in self.products() if needs_restock(product)]
