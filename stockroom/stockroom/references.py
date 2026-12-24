"""References for orders. They depend on the date and on chance."""
import random
from datetime import date


def new_reference(clock=date.today, rng=random):
    """Return a reference such as ORD-20270115-0427."""
    return f"ORD-{clock():%Y%m%d}-{rng.randrange(10_000):04}"
