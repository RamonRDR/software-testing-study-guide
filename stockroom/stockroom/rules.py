"""Stock rules. Pure functions: no files, database, clock or network."""
from dataclasses import dataclass, replace
import re

SKU_PATTERN = re.compile(r"[A-Z]{3}-[0-9]{3}")


class InsufficientStock(Exception):
    """The operation would take more units than the product has."""


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    quantity: int
    reorder_point: int

    def __post_init__(self):
        _require_text("sku", self.sku)
        _require_text("name", self.name)
        if not SKU_PATTERN.fullmatch(self.sku):
            raise ValueError("sku must look like ABC-123")
        if not self.name.strip():
            raise ValueError("name must not be empty")
        _require_whole_number("quantity", self.quantity, minimum=0)
        _require_whole_number("reorder_point", self.reorder_point, minimum=0)


def _require_text(field, value):
    if not isinstance(value, str):
        raise TypeError(f"{field} must be text")


def _require_whole_number(field, value, minimum):
    # bool is a subclass of int in Python, so True would pass as 1.
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{field} must be a whole number")
    if value < minimum:
        raise ValueError(f"{field} must be at least {minimum}")


def receive(product, amount):
    """Return the product with amount more units."""
    _require_whole_number("amount", amount, minimum=1)
    return replace(product, quantity=product.quantity + amount)


def remove(product, amount):
    """Return the product with amount fewer units, never below zero."""
    _require_whole_number("amount", amount, minimum=1)
    if amount > product.quantity:
        raise InsufficientStock(
            f"{product.sku} has {product.quantity} units, cannot remove {amount}")
    return replace(product, quantity=product.quantity - amount)


def needs_restock(product):
    """A product needs restock when it is at or below its reorder point."""
    return product.quantity <= product.reorder_point
