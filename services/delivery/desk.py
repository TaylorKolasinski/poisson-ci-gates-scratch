"""A delivery desk that answers from the order system, asynchronously."""
import asyncio

import orders
from poisson_prove import Episode

TRIES = 1


async def look_up(order):
    for left in reversed(range(TRIES)):
        try:
            return await asyncio.to_thread(orders.lookup_order, order)
        except Exception:
            if not left:
                raise


async def answer(order):
    try:
        state = await look_up(order)
    except Exception:
        return Episode(outcome="unresolved", t=0.0, horizon=1.0, meta={})
    return Episode(outcome="resolved", t=1.0, horizon=1.0, meta={"reply": f"Order {order} is {state}."})


def desk(cfg, seed):
    return asyncio.run(answer(cfg["input"]))
