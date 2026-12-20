# (c) 2026 Vlad-Andrei Pomirleanu
"""Read only the requested partition from a digest-checked archive."""

import json, pickle, hashlib
from pathlib import Path
from protect import AUTHOR, XI, SOURCE, digest
import numpy as np
from omega.guards import install

install()

SETS = ("A", "D", "R1", "Scratch", "R2")
REGISTER = Path("protocol/inputs.json")
ARCHIVES = {k: SOURCE / "data/jobs" / (k + ".pkl") for k in SETS if k != "Scratch"} | {
    "Scratch": XI / ".cache/holdout.pkl"
}


def read(p):
    def invalid(_):
        raise ValueError("Nonfinite JSON")

    def unique(entries):
        result = dict(entries)
        if len(result) != len(entries):
            raise ValueError("Repeated key")
        return result

    return json.loads(Path(p).read_text(), parse_constant=invalid, object_pairs_hook=unique)


def serialize(data):
    return json.dumps(data, indent=2, sort_keys=True, allow_nan=False) + "\n"


def manifest():
    frozen = read(XI / "results/holdout.json")
    if digest(Path("protocol/scratch.json")) != frozen["manifest"]:
        raise ValueError("Scratch assignment")
    entries = {}
    for task, p in ARCHIVES.items():
        key = digest(p)
        if task == "Scratch":
            good = frozen["sha256"]
        else:
            good = read("protocol/" + ("design" if task in ("A", "D") else "public") + ".json")[
                task
            ]
        if key != good:
            raise ValueError(task)
        entries[task] = key
    return dict(
        author=AUTHOR,
        archives=entries,
        scratch=frozen["manifest"],
        public={p.name: digest(p) for p in Path("core/protocol").glob("*splits.json")},
    )


def dataset(task, include_test=False):
    if include_test:
        from seal import verify

        verify()
    raw = ARCHIVES[task].read_bytes()
    if hashlib.sha256(raw).hexdigest() != read(REGISTER)["archives"][task]:
        raise ValueError("Archive changed")
    allowed = ("train", "val", "test") if include_test else ("train", "val")
    # The original pickle contains all three sets. Discard all other partitions at the boundary.
    parts = pickle.loads(raw)
    return {k: parts[k] for k in allowed}


def observed(e, task):
    if task in ("R1", "Scratch"):
        return dict(feats=np.ascontiguousarray(e["feats"][:, :4]))
    return {k: e[k] for k in ("feats", "M", "chords")}


def signature(e, task):
    h = hashlib.sha256()
    for k, v in sorted(observed(e, task).items()):
        z = np.ascontiguousarray(v)
        h.update(k.encode() + str((z.shape, z.dtype)).encode() + z.tobytes())
    return h.hexdigest()


if __name__ == "__main__":
    with REGISTER.open("x") as f:
        f.write(serialize(manifest()))
