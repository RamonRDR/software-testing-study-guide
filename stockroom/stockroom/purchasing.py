"""How much to order from the supplier, who only sells whole boxes."""
from stockroom.rules import _require_whole_number, needs_restock


def boxes_to_order(product, target, box):
    """Return the whole boxes that bring the product to at least target units.

    A product above its reorder point needs no order.
    """
    _require_whole_number("target", target, minimum=1)
    _require_whole_number("box", box, minimum=1)
    if target <= product.reorder_point:
        raise ValueError("target must be above the reorder point")
    if not needs_restock(product):
        return 0
    missing = target - product.quantity
    return (missing + box - 1) // box
