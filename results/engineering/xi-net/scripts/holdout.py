# (c) 2026 Vlad-Andrei Pomirleanu
"""Materialize the verified scratch manifest after qualification and freeze."""

import hashlib, json, pickle
from pathlib import Path
import numpy as np
from protect import digest

SPEC = Path("protocol/scratch.json")
POOL = Path("results/pool.json")
TARGET = Path(".cache/holdout.pkl")
DESCRIPTION = Path("results/holdout.json")
SEAL = Path("results/xi_code_lock/holdout_sha256.txt")
AUTHOR = "(c) 2026 Vlad-Andrei Pomirleanu"


def metadata(replay=False):
    import pool
    from partition import check

    d = json.loads(POOL.read_text())
    if replay and d != pool.survey():
        raise ValueError("Survey mismatch")
    spec = json.loads(SPEC.read_text())
    result = check(spec, d, True)
    if json.loads(json.dumps(result)) != json.loads(Path("results/partition.json").read_text()):
        raise ValueError("Partition witness mismatch")
    if {s for v in spec["groups"].values() for s in v.values() if set(s) - set("ACGU")}:
        raise ValueError("Unresolved alphabet")
    return spec, d, result


def positions(path, n):
    import gemmi

    b = gemmi.cif.read(str(path)).sole_block()
    items = [
        "label_atom_id",
        "label_seq_id",
        "pdbx_PDB_model_num",
        "occupancy",
        "label_alt_id",
        "Cartn_x",
        "Cartn_y",
        "Cartn_z",
    ]
    options = {}
    for row in b.find("_atom_site.", items):
        if row[2] != "1" or not row[1].isdigit() or gemmi.cif.as_string(row[0]) != "C4'":
            continue
        i = int(row[1]) - 1
        priority = (-float(row[3]), row[4])
        if i not in options or priority < options[i][0]:
            options[i] = (priority, [float(row[k]) for k in (5, 6, 7)])
    if set(options) != set(range(n)):
        raise ValueError("Missing position")
    x = np.array([options[i][1] for i in range(n)], dtype="f")
    if not np.isfinite(x).all():
        raise ValueError("Nonfinite position")
    return x


def build(replay=False):
    from release_gate import verify_local

    lock = verify_local()
    from pool import RAW
    from assemble import features

    spec, d, evidence = metadata(replay)
    table = {}
    for group in ("train", "val", "test"):
        table[group] = []
        for key, seq in sorted(spec["groups"][group].items()):
            path = RAW / (key + ".cif.gz")
            if digest(path) != d["entries"][key]["file"]:
                raise ValueError(key)
            x = positions(path, len(seq))
            # Input construction uses the length and sequence only.
            ex = features(dict(id=key, seq=seq, X=np.zeros_like(x)), True)
            ex["X"] = x
            table[group].append(ex)
    raw = pickle.dumps(table, protocol=5)
    record = dict(
        author=AUTHOR,
        sha256=hashlib.sha256(raw).hexdigest(),
        manifest=digest(SPEC),
        lock=lock,
        overlap=True,
        census=evidence["groups"],
    )
    if replay:
        if raw != TARGET.read_bytes() or record != json.loads(DESCRIPTION.read_text()):
            raise ValueError("Archive replay differs")
        check()
    else:
        for path, content in (
            (TARGET, raw),
            (DESCRIPTION, (json.dumps(record, indent=2, sort_keys=True) + "\n").encode()),
        ):
            with path.open("xb") as f:
                f.write(content)
        with SEAL.open("x") as f:
            f.write(stamp())
    return record


def stamp():
    return "".join(f"{digest(p)}  {p.as_posix()}\n" for p in (TARGET, DESCRIPTION))


def check():
    from release_gate import verify

    locked = verify()
    meta = json.loads(DESCRIPTION.read_text())
    if meta["lock"] != locked or meta["manifest"] != digest(SPEC) or stamp() != SEAL.read_text():
        raise ValueError("Scratch manifest change")
    return meta["sha256"]


if __name__ == "__main__":
    print(json.dumps(build(), indent=2))
