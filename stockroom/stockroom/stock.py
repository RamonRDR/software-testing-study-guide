"""The products of the stockroom. Unlike the rules, a Stock changes in place."""
from stockroom import rules


class UnknownProduct(Exception):
    """No product has this SKU."""


class Stock:
    def __init__(self, products=()):
        self._products = {}
        for product in products:
            self.add(product)

    def add(self, product):
        """Add a new product. Each SKU appears only once."""
        if product.sku in self._products:
            raise ValueError(f"{product.sku} is already in the stock")
        self._products[product.sku] = product

    def get(self, sku):
        """Return the product with this SKU."""
        if sku not in self._products:
            raise UnknownProduct(f"{sku} is not in the stock")
        return self._products[sku]

    def products(self):
        """Return the products in SKU order."""
        return [self._products[sku] for sku in sorted(self._products)]

    def receive(self, sku, amount):
        """Add units to one product."""
        self._products[sku] = rules.receive(self.get(sku), amount)

    def remove(self, sku, amount):
        """Take units from one product."""
        self._products[sku] = rules.remove(self.get(sku), amount)

    def remove_all(self, amounts):
        """Take units from several products, all of them or none.

        amounts maps each SKU to the units to take.
        """
        changed = {sku: rules.remove(self.get(sku), amount)
                   for sku, amount in amounts.items()}
        self._products.update(changed)

    def to_restock(self):
        """Return the SKUs that need restock, in order."""
        return [p.sku for p in self.products() if rules.needs_restock(p)]
