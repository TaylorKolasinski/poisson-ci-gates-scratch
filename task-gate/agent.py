"""Try the wrong-state response for requests that need two steps."""
import os

from poisson_tasks.agent_example import main

two_steps = os.environ["POISSON_TASKS_TASK"].startswith("depth:d2 ")
raise SystemExit(main(["--wrong", "wrong_state"] if two_steps else []))
