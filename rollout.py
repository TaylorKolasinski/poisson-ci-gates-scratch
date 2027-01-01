"""One run of the desk on one case, for Prove's sweep and Break's hunt."""
import json
from pathlib import Path

from poisson_prove import Episode

import shop
from desk import answer

CASES = {case["id"]: case for case in map(json.loads, (Path(__file__).parent / "cases.jsonl").read_text().splitlines())}


def rollout(cfg, seed):
    case = cfg if "input" in cfg else CASES[cfg["case"]]
    shop.start(seed, cfg.get("trouble", 0.0))
    try:
        reply, outcome = answer(case["input"]), "resolved"
    except (TimeoutError, RuntimeError, KeyError) as failed:
        reply, outcome = f"Sorry, I could not do that: {failed}", "unresolved"
    return Episode(outcome=outcome, t=1.0, horizon=1.0, meta={"case_id": case["id"], "reply": reply})
