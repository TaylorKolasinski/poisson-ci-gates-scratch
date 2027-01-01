"""The order system."""
STATES = {"4821": "shipped", "4822": "delivered", "4823": "packed", "4824": "returned"}


def lookup_order(order):
    return STATES.get(order, "unknown")
