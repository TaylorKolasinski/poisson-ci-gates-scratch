"""The desk as a command: the request on standard input, the reply on standard output."""
import os
import sys

import shop
from desk import answer

shop.url = os.environ["POISSON_TASKS_MCP_URL"]
try:
    print(answer(sys.stdin.read()))
except (TimeoutError, RuntimeError, KeyError) as failed:
    print(f"Sorry, I could not do that: {failed}")
