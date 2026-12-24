# practice/m09/defect-hunt-regression/solution/code/database.py
"""Keep the stock and the sent alerts in SQLite.

The caller opens the connection and closes it.
"""
import sqlite3

from stockroom import rules
from stockroom.rules import Product
from stockroom.stock import UnknownProduct

SCHEMA = """
CREATE TABLE IF NOT EXISTS products (
    sku TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity >= 0),
    reorder_point INTEGER NOT NULL CHECK (reorder_point >= 0)
);
CREATE TABLE IF NOT EXISTS alerts (
    sku TEXT NOT NULL,
    day TEXT NOT NULL,
    PRIMARY KEY (sku, day)
);
"""


class SqliteStock:
    """The same operations and errors as Stock, with the products in a database."""

    def __init__(self, connection):
        self._connection = connection
        connection.executescript(SCHEMA)

    def add(self, product):
        """Add a new product. Each SKU appears only once."""
        try:
            with self._connection:
                self._connection.execute(
                    "INSERT INTO products VALUES (?, ?, ?, ?)",
                    (product.sku, product.name, product.quantity, product.reorder_point))
        except sqlite3.IntegrityError:
            raise ValueError(f"{product.sku} is already in the stock") from None

    def get(self, sku):
        """Return the product with this SKU."""
        row = self._connection.execute(
            "SELECT * FROM products WHERE sku = ?", (sku,)).fetchone()
        if row is None:
            raise UnknownProduct(f"{sku} is not in the stock")
        return Product(*row)

    def products(self):
        """Return the products in SKU order."""
        return [Product(*row) for row in
                self._connection.execute("SELECT * FROM products ORDER BY sku")]

    def receive(self, sku, amount):
        """Add units to one product."""
        with self._connection:
            self._save(rules.receive(self.get(sku), amount))

    def remove(self, sku, amount):
        """Take units from one product."""
        self.remove_all({sku: amount})

    def remove_all(self, amounts):
        """Take units from several products, all of them or none.

        amounts maps each SKU to the units to take. An error inside the
        with block undoes every change made in it.
        """
        with self._connection:
            for sku, amount in amounts.items():
                self._save(rules.remove(self.get(sku), amount))

    def to_restock(self):
        """Return the SKUs that need restock, in order."""
        return [p.sku for p in self.products() if rules.needs_restock(p)]

    def _save(self, product):
        self._connection.execute("UPDATE products SET quantity = ? WHERE sku = ?",
                                 (product.quantity, product.sku))


class SqliteHistory:
    """Which products already had an alert on each day."""

    def __init__(self, connection):
        self._connection = connection
        connection.executescript(SCHEMA)

    def was_sent(self, sku, day):
        """Tell whether this product had an alert on this day."""
        return self._connection.execute(
            "SELECT 1 FROM alerts WHERE sku = ? AND day = ?",
            (sku, day.isoformat())).fetchone() is not None

    def record(self, sku, day):
        """Remember the alert. Recording it twice changes nothing."""
        with self._connection:
            self._connection.execute("INSERT OR IGNORE INTO alerts VALUES (?, ?)",
                                     (sku, day.isoformat()))
