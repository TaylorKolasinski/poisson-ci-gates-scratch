def total(items):
    """What the basket costs."""
    return sum(item["price"] * item.get("qty", 1) for item in items)
