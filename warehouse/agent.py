from random import Random

from poisson_prove import Episode


def check_stock(item):
    return {"bolts": 20, "clips": 8, "pins": 15}[item]


def find_bins(quantity):
    return ["A", "B"] if quantity <= 4 else ["C", "D"]


def reserve(ledger, item, quantity, bin_id):
    ledger[bin_id] = (item, quantity)


def pack(cfg, seed):
    item, count = cfg["input"].split()
    quantity = int(count)
    try:
        stock = check_stock(item)
    except TimeoutError:
        stock = check_stock(item)
    if quantity > stock:
        return Episode(outcome="short", t=1.0, horizon=1.0)
    try:
        options = find_bins(quantity)
    except TimeoutError:
        options = find_bins(quantity)
    bin_id = Random(seed).choice(options)
    ledger = {}
    try:
        reserve(ledger, item, quantity, bin_id)
    except TimeoutError:
        reserve(ledger, item, quantity, bin_id)
    return Episode(outcome="packed", t=1.0, horizon=1.0, meta=ledger)
