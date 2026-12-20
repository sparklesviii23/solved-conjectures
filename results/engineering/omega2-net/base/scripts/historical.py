"""Re-evaluate the original KBC gates without writing to that project."""

import argparse
import json
import sys
from pathlib import Path

from lock import digest, originals


def evaluate(folder):
    originals(folder)
    sys.path.insert(0, str(folder / "src"))
    from benchmarks.make_kbc_report import Data, verdicts

    rows = verdicts(Data())
    text = (folder / "RESULTS_KBC.md").read_text()
    decisions = []
    for key, label, limit, value, passed in rows:
        printed = [line for line in text.splitlines() if line.startswith(f"| {key} |")]
        if len(printed) != 1 or ("**PASS**" if passed else "**FAIL**") not in printed[0]:
            raise ValueError(f"Original decision differs for {key}")
        decisions.append(dict(key=key, label=label, limit=limit, value=value, passed=bool(passed)))
    if len(decisions) != 24:
        raise ValueError("Missing original decision")
    paths = list((folder / "results").glob("kbc_*.json"))
    paths.extend(
        [
            folder / "RESULTS_KBC.md",
            folder / "src/benchmarks/make_kbc_report.py",
            folder / "src/kbc/criteria.py",
        ]
    )
    hashes = {str(p.relative_to(folder)): digest(p) for p in sorted(paths)}
    record = dict(source_sha256=hashes, decisions=decisions)
    dest = Path("protocol/kbc_summary.json")
    out = json.dumps(record, ensure_ascii=False, indent=2) + "\n"
    if dest.exists() and dest.read_text() != out:
        raise RuntimeError("Archived decisions differ")
    if not dest.exists():
        dest.write_text(out)
    originals(folder)
    print(sum(d["passed"] for d in decisions), "of", len(decisions))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("folder", type=Path)
    evaluate(p.parse_args().folder.resolve())
