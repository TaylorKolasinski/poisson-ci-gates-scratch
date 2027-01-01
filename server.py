"""Stands in for an MCP server: it lists its tools by name, and a tool is called by its name."""
STATES = {"4821": "shipped", "4822": "delivered", "4823": "packed", "4824": "returned"}


def list_tools():
    return ["orders/lookup"]


def call_tool(name, order):
    if name != "orders/lookup":
        raise KeyError(name)
    return STATES.get(order, "unknown")


def carrier_status(state):
    return {"shipped": "on its way", "delivered": "left at the door"}.get(state, "not with the carrier")
