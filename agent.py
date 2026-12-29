from random import Random

from poisson_prove import Episode


def check_stock(item):
    return {"bolts": 20, "clips": 8, "pins": 15}[item]


def find_bins(quantity):
    return ["A", "B"] if quantity <= 4 else ["C", "D"]


def reserve(ledger, item, quantity, bin_id):
    ledger[bin_id] = (item, quantity)


def pack(cfg, seed):
    return Episode(outcome="failed", t=1.0, horizon=1.0)
