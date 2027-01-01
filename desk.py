"""An order desk whose tools come from a server, under the names the server gives them."""
from functools import partial

from poisson_break.apply import wrap
from poisson_prove import Episode

import server

TRIES = 3
TOOLS = {name: wrap(name, partial(server.call_tool, name)) for name in server.list_tools()}


def ask(tool, *words):
    for left in reversed(range(TRIES)):
        try:
            return tool(*words)
        except Exception:
            if not left:
                raise


def desk(cfg, seed):
    try:
        state = ask(TOOLS["orders/lookup"], cfg["input"])
        where = ask(lambda s: server.carrier_status(s), state)
    except Exception:
        return Episode(outcome="unresolved", t=0.0, horizon=1.0, meta={})
    return Episode(outcome="resolved", t=1.0, horizon=1.0, meta={"reply": f"Order {cfg['input']} is {state}, {where}."})
