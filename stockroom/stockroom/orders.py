"""What to do with an order. The answer depends on three conditions together."""
from stockroom.rules import _require_whole_number


def decide_order(product, amount, *, paid, backorder_allowed):
    """Return "ship", "hold", "backorder" or "reject".

    With enough stock, a paid order ships and an unpaid one is held.
    Without enough stock, the order waits as a backorder when that is allowed
    and is rejected when it is not. Payment does not matter in that case.
    """
    _require_whole_number("amount", amount, minimum=1)
    if amount <= product.quantity:
        return "ship" if paid else "hold"
    return "backorder" if backorder_allowed else "reject"
