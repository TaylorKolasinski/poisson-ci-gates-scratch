"""A returns desk: says whether an order can still be returned."""
from poisson_prove import Episode

from returns_app.reading import read_order


def desk(cfg, seed):
    state = read_order(cfg["input"])
    if state is None:
        return Episode(outcome="unresolved", t=0.0, horizon=1.0, meta={})
    return Episode(outcome="resolved", t=1.0, horizon=1.0, meta={"can_return": state == "delivered"})
