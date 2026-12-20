# (c) 2026 Vlad-Andrei Pomirleanu
"""Exercise every trial and replay path on validation examples only."""

from bootstrap import start, environment, PYTHON

if __name__ == "__main__":
    start()
from pathlib import Path
import sys, subprocess, json
from seal import LOCK
from inputs import dataset, read, SETS
from records import verify_trial, receipt, scale_row, log_text, check_prediction, ribbon_row
from register import CRITERIA, THETA
from evidence import require
from negatives import audit
from pilots import begin, record

ROOT = Path(".cache/checks")
SYSTEMS = ("scale_256","ribbon_512","ribbon_1024")


def verify_rows():
    results = {}
    for task in SETS:
        key = task + "_" + THETA + "_0"
        folder = ROOT / key
        row = read(folder / "result.json")
        opts = read(CRITERIA)
        opts["budgets"][task] = row["budget_ns"] // 10**9
        require(row["split"] == "val" and row["lock"] is None)
        receipt(row, key, None, opts, 0)
        log_text(row)
        summary = verify_trial(row, key, opts, dataset(task), folder, "val")
        results[task] = dict(summary=summary, trace=row["trace"], time_ns=row["training_ns"])
        print(task, summary.get("rmsd", summary.get("dist")), summary.get("agreement"), flush=True)
    for key in SYSTEMS:
        s = read(ROOT/key/"result.json")
        receipt(s,key,None,opts,0)
        log_text(s)
        arrays = check_prediction(s,ROOT/key)
        results[key] = (scale_row(s,key,opts) if key.startswith("scale_") else
                        ribbon_row(s,key,opts,arrays))
    return results


def run(name, phase, seconds):
    require(not LOCK.exists())
    env = environment()
    restore = {}
    for task in [*SETS,*SYSTEMS]:
        key = task + "_" + THETA + "_0" if task in SETS else task
        file = ROOT / key / "result.json"
        if not file.exists():
            budget = seconds if task in ("R1", "Scratch") else 3
            subprocess.run(
                [str(PYTHON), "-B", "scripts/job.py", key, str(budget)], env=env, check=True
            )
        if key in SYSTEMS or task in SETS:
            data = subprocess.check_output(
                [str(PYTHON), "-B", "scripts/replay.py", "--dev", key], env=env, text=True
            )
            restore[key] = json.loads(data)
            print("Replayed", key, restore[key]["samples"], flush=True)
    begin()
    results = verify_rows()
    tests = audit(None, ROOT, phase)
    print("Faults rejected", len(tests), flush=True)
    record(name, dict(views=results, restore=restore, negative=tests))


if __name__ == "__main__":
    run(sys.argv[1], Path(sys.argv[2]), int(sys.argv[3]))
