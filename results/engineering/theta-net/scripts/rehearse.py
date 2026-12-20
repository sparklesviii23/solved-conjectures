# (c) 2026 Vlad-Andrei Pomirleanu
"""Exercise every trial and replay path on validation examples only."""

from bootstrap import start, environment, PYTHON

if __name__ == "__main__":
    start()
from pathlib import Path
import sys, subprocess, json
from seal import LOCK
from inputs import dataset, read, SETS
from records import verify_trial, receipt, scale_row, log_text
from register import CRITERIA, THETA
from evidence import require
from negatives import audit
from pilots import begin, record

ROOT = Path(".cache/checks")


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
    s = read(ROOT / "scale_256/result.json")
    receipt(s, "scale_256", None, opts, 0)
    log_text(s)
    results["scale_256"] = scale_row(s, "scale_256", opts)
    return results


def run(name, phase, seconds):
    require(not LOCK.exists())
    env = environment()
    restore = {}
    for task in [*SETS, "scale"]:
        key = task + "_" + THETA + "_0" if task != "scale" else "scale_256"
        file = ROOT / key / "result.json"
        if not file.exists():
            budget = seconds if task in ("R1", "Scratch") else 3
            subprocess.run(
                [str(PYTHON), "-B", "scripts/job.py", key, str(budget)], env=env, check=True
            )
        if task != "scale":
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
