import json
import sys
from pathlib import Path

path = sys.argv[1]
text = Path(path).read_text(encoding="utf-8")
if not text.strip():
    print(f"**Prove: refused**\n\nThe check compared nothing, so {path} is empty. The job's log says why.")
    sys.exit()
result = json.loads(text)
print(f"**Prove: {result['verdict']}**\n\n{result['sentence']}")
counted = [(event, cell) for event, e in result["by_event"].items() for cell in e["cells"] if cell.get("holm_one_sided", cell["holm"])]
if counted:
    print("\n| event | condition | before | after | change |\n|---|---|---|---|---|")
for event, cell in counted:
    condition = " · ".join(f"{axis} {value}" for axis, value in cell["config"].items())
    before, after = ("–" if r is None else f"{r:.0%}" for r in (cell["rate_a"], cell["rate_b"]))
    print(f"| {event} | {condition} | {before} | {after} | {cell['verdict']} |")
