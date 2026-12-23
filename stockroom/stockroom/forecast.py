"""How long the stock lasts. A pure function with a result that may not be whole."""


def days_left(product, daily_use):
    """Return how many days the stock lasts when daily_use units leave each day."""
    if isinstance(daily_use, bool) or not isinstance(daily_use, (int, float)):
        raise TypeError("daily_use must be a number")
    if not daily_use > 0:
        raise ValueError("daily_use must be greater than 0")
    return product.quantity / daily_use
