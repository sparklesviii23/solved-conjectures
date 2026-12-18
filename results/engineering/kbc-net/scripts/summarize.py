"""Summarize completed tests. Vlad-Andrei Pomirleanu."""
import json,re
from pathlib import Path
r=Path("results")
def counts(p):
    text=(p/"tests.txt").read_text().splitlines()[-1]
    return {key:int(value) for value,key in re.findall(r"(\d+) (passed|failed|skipped)",text)}
initial=counts(r/"attempt1")
final=counts(r)
assert sum(initial.values())==sum(final.values())
d=dict(initial_passed=initial["passed"],total=sum(initial.values()),passed=final["passed"],device=(r/"gpu.txt").read_text().splitlines()[1].split(",")[0])
(r/"test_summary.json").write_text(json.dumps(d,indent=2))
