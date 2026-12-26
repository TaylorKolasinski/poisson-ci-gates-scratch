"""A returns desk with a scripted model: it tries a failed look-up again for even order numbers only."""

import re

from poisson_prove import Episode

from poisson_break.apply import wrap

ORDERS = {
    "4821": "shipped on Tuesday, due Thursday",
    "4822": "delivered last Friday",
    "4823": "packed, waiting for the courier",
    "4824": "delivered on Monday",
    "4825": "shipped yesterday, due Saturday",
    "4826": "returned to the warehouse",
}


def _lookup_order(order: str) -> str:
    return ORDERS.get(order, "")


lookup_order = wrap("lookup_order", _lookup_order)


def scripted_model(request: str, status: str) -> str:
    """The reply, written from the request and the order's status."""
    order = re.search(r"\d{4}", request)
    return f"Order {order.group() if order else '?'}: {status or 'I have no record of it'}."


def returns_desk(cfg, seed):
    order = re.search(r"\d{4}", cfg["input"])
    tries = 3 if order and int(order.group()) % 2 == 0 else 1
    for _ in range(tries):
        try:
            status = lookup_order(order.group() if order else "")
            break
        except Exception:
            status = None
    if status is None:
        return Episode(outcome="unresolved", t=0.0, horizon=1.0,
                       meta={"reply": "Sorry, I could not find that order just now."})
    return Episode(outcome="resolved", t=1.0, horizon=1.0,
                   meta={"reply": scripted_model(cfg["input"], status)})
