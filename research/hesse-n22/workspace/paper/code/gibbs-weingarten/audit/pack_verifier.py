"""Build the single-file verifier from the current evaluator shortlist."""

import argparse
import csv
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from fixtures_exact import BENCHMARKS, parse_proposals, structured


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FILES = {
    "refined_upper.py": HERE/"refined_upper.py",
    "__main__.py": HERE/"replay.py",
    "gibbs_interval.py": HERE/"gibbs_interval.py",
    "fixtures_exact.py": HERE/"fixtures_exact.py",
    "power_audit.py": HERE/"power_audit.py",
    "design_caps.py": ROOT/"design_caps.py",
    "hesse_laplace.py": ROOT/"hesse_laplace.py",
    "hesse_power.py": ROOT/"hesse_power.py",
    "canonical_dual.py": ROOT/"evaluator/canonical_dual.py",
    "invariants.py": ROOT/"analytic/invariants.py",
    "obstructions.py": ROOT/"analytic/obstructions.py",
}


def source():
    parser = argparse.ArgumentParser()
    parser.add_argument("table", type=Path)
    table = parser.parse_args().table
    with table.open() as stream:
        all_rows = list(csv.DictReader(stream))
    selected = {}
    named_priors = {name: {} for name in BENCHMARKS}
    for row in all_rows:
        if row["name"] in named_priors and row["method"] == "gibbs" and row["law"] in {"em","target_em"}:
            named_priors[row["name"]].setdefault(row["parameter"], {})[row["law"]] = row["weights"].split(";")
        if row["method"] == "gibbs" and row["parameter"] in {"2","4","8","16"}:
            key = (int(row["d"]), int(row["parameter"]), row["law"])
            if key not in selected or float(row["log_z_at_target"]) < float(selected[key]["log_z_at_target"]):
                selected[key] = row
    candidates = []
    proposal_names = set()
    for (d, beta, prior), row in sorted(selected.items()):
        name = row["name"]
        if structured(name) is None:
            proposal_names.add(name)
        candidates.append({"dimension": d, "name": name, "beta": beta, "prior": prior,
                           "target": row["target_v"], "weights": row["weights"].split(";")})
    with (ROOT/"evaluator/results/fixtures.txt").open() as stream:
        rows = {name: matrix for name, _, matrix in parse_proposals(stream) if name in proposal_names}
    assert rows.keys() == proposal_names, proposal_names - rows.keys()
    return {"source": table.name, "candidates": candidates, "decimal_proposals": rows, "benchmark_priors": named_priors}


def build(data):
    (HERE/"replay_data.json").write_text(json.dumps(data, sort_keys=True, indent=2)+"\n")
    with ZipFile(ROOT/"verify_gibbs.pyz", "w", compression=ZIP_DEFLATED, compresslevel=9) as package:
        for archive_name, path in {**FILES, "replay_data.json": HERE/"replay_data.json"}.items():
            metadata = ZipInfo(archive_name, (2026, 1, 1, 0, 0, 0))
            metadata.compress_type = ZIP_DEFLATED
            package.writestr(metadata, path.read_bytes())


if __name__ == "__main__":
    build(source())
