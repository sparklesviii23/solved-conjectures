# (c) 2026 Vlad-Andrei Pomirleanu
"""Store numerical diagnostics for each development rehearsal."""

from pathlib import Path
import re, sys
from pilots import begin, record
from inputs import read
from protect import digest
import numpy as np


def rehearsal(name, explanation):
    folder = Path(".cache") / name
    data = {}
    for file in sorted(folder.glob("*.log")):
        text = file.read_text()
        passed = re.search(r"(\d+) passed", text)
        failed = re.search(r"(\d+) failed", text)
        row = dict(
            sha256=digest(file),
            passed=int(passed[1]) if passed else 0,
            failed=int(failed[1]) if failed else 0,
        )
        if file.stem.startswith("compare_"):
            row["cases"] = [
                r for r in text.splitlines() if r.startswith(("cpu ", "mlx ", "metal "))
            ]
        data[file.stem] = row
    checks = {}
    for file in sorted(folder.glob("evidence_*.json")):
        e = read(file)
        checks[file.stem] = dict(
            timing={
                k: float(np.max(np.median([r[k] for r in e["timings"]], axis=1))) / 1.0e6
                for k in ("modes", "partition")
            },
            patch=e["patch"],
            subnormals=e["subnormals"],
            blocked=e["blocked"],
        )
    if (folder / "run.json").exists():
        run = read(folder / "run.json")
    else:
        run = None
    record(name, dict(logs=data, checks=checks, rehearsal=run, explanation=explanation))


if __name__ == "__main__":
    begin()
    rehearsal(sys.argv[1], sys.argv[2])
