"""Recover score-only trial inputs using the archived runner and its original launch flags."""

import argparse
from collections import Counter
from hashlib import sha256
import gzip
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np


HERE = Path(__file__).resolve().parent
OLD = HERE.parent.parent / "qutrit-075-direct" / "search"


def configuration(name):
    if name == "polar":
        return dict(seed=375, trials=600, rounds=1, walk_min=-3.5, walk_max=-0.3,
                    mode="polar", binary=False, block=False, start=[OLD/"fixed.json"])
    starts = [OLD/"fixed_first.json"]
    for pattern in ("hesse_volascent_*.npz", "hesse_detmon_vol*.npz"):
        starts.extend(sorted((HERE/"full_seeds").glob(pattern)))
    assert len(starts) == 7
    return dict(seed=2375, trials=440, rounds=12, walk_min=-2.5, walk_max=-0.5,
                mode="pointwise", binary=True, block=True, start=starts)


def replay(name, limit=None):
    with gzip.open(OLD/(name+".trials.json.gz"), "rt") as source:
        recorded = json.load(source)
    namespace = {"__name__": "archive_replay"}
    runner = OLD/"adversarial.py"
    exec(compile(runner.read_bytes(), str(runner), "exec"), namespace)
    solve = namespace["solve"]
    counters = Counter()
    maxima = {}
    flags = configuration(name)
    if limit is not None:
        flags["trials"] = min(limit, flags["trials"])
    args = SimpleNamespace(**flags, exception=-1, belt=False, out=HERE/(name+"-replayed.json"))

    with gzip.open(HERE/(name+"-recovered.jsonl.gz"), "wt", compresslevel=3) as output:
        def capture(geometry, *args):
            found, values = solve(geometry, *args)
            row = recorded[counters["trials"]]
            counters["trials"] += 1
            deltas = {k: abs(v-found[k]) for k, v in row.items()
                      if k in found and isinstance(v, (int, float))}
            for key, distance in deltas.items():
                maxima[key] = max(maxima.get(key, 0.0), distance)
            if deltas and max(deltas.values()) <= 1e-7:
                counters["scalar_match"] += 1
            if row["b1"] > 0:
                counters["archived_positive"] += 1
                cost = np.einsum("it,itab->iab", values, geometry.operator)
                json.dump(dict(trial=row["trial"], archived_b1=row["b1"], replay=found,
                               frame=namespace["pack"](geometry.frame), cost=namespace["pack"](cost)),
                          output, separators=(",", ":"))
                output.write("\n")
                output.flush()
            if counters["trials"] % 25 == 0:
                print(name, "replayed", counters, "largest B1 delta", maxima["b1"], flush=True)
            return found, values

        namespace["solve"] = capture
        namespace["run"](args)
    with gzip.open(args.out.with_suffix(".trials.json.gz"), "rt") as source:
        rerun = json.load(source)
    counters["family_match"] = sum(a["family"] == b["family"] for a, b in zip(recorded, rerun))
    counters["complete_row_match"] = sum(a == b for a, b in zip(recorded, rerun))
    original_bytes = gzip.decompress((OLD/(name+".trials.json.gz")).read_bytes())
    replayed_bytes = gzip.decompress(args.out.with_suffix(".trials.json.gz").read_bytes())
    if flags["trials"] == len(recorded):
        assert replayed_bytes == original_bytes
    with (HERE/(name+"-replay-summary.json")).open("w") as output:
        json.dump(dict(counts=counters, largest_deltas=maxima,
                       archived_sha256=sha256(original_bytes).hexdigest(),
                       replayed_sha256=sha256(replayed_bytes).hexdigest()), output, indent=2)
        output.write("\n")
    print(name, dict(counters), maxima, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", choices=("polar", "full"))
    parser.add_argument("--limit", type=int)
    args = parser.parse_args()
    replay(args.run, args.limit)
