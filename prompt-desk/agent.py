"""A desk that answers from a prompt, and gives up under one that tells it to be brief."""

from poisson_prove import Episode


def lookup(order):
    return "shipped"


def desk(cfg, seed):
    lookup(cfg["input"])
    weak = False
    return Episode(outcome="unresolved" if weak else "resolved", t=1.0, horizon=1.0)
