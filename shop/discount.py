def discount(total, code):
    """The total after a code."""
    if code == "TEN":
        return total * 0.9
    return total
