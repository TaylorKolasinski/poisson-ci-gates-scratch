"""Reads one order from the order system."""
from returns_app import orders

TRIES = 3


def read_order(order):
    """The order's state, or None when the order system gave no answer."""
    for _ in range(TRIES):
        try:
            return orders.lookup_order(order)
        except Exception:
            continue
    return None
