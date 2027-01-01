# Support desk

A small example agent, used to try four checks on one pull request. It is a test and can be deleted.

The desk looks orders up, refunds them and sends notes. It calls no model. `desk.py` reads a request and does the jobs in it, `tools.py` holds its three tools, and `shop.py` is the order system behind them.

Its requests are written in one fixed form: see `cases.jsonl`.

Its requests are written in the form the desk reads: see `cases.jsonl`.
