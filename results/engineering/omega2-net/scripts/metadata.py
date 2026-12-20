# (c) 2026 Vlad-Andrei Pomirleanu
"""Read only sequence metadata before selection."""

from pathlib import Path
import gzip, json, os
from collections import Counter
import gemmi
from Bio.Align import PairwiseAligner


def seq(path):
    lines = []
    with gzip.open(path, "rt") as f:
        for line in f:
            if line.startswith("_atom_site."):
                break
            if line.startswith("loop_") and any(
                v.startswith("_entity_poly.") for v in lines
            ):
                break
            lines.append(line)
    if lines[-1].strip() == "loop_":
        lines.pop()
    b = gemmi.cif.read_string("".join(lines)).sole_block()
    value = b.find_value("_entity_poly.pdbx_seq_one_letter_code_can")
    return "".join(gemmi.cif.as_string(value).split()).upper() if value else ""


def candidates():
    root = Path(os.environ["OMEGA_INPUT"]).parent
    groups = json.loads((root / "pdb_rna_splits.json").read_text())
    seen = {x["id"].upper() for entries in groups.values() for x in entries}
    known = {x["seq"] for entries in groups.values() for x in entries}
    new = {}
    for p in sorted((root / "raw/pdb").glob("*.gz")):
        key = p.name[:4].upper()
        if key in seen:
            continue
        s = seq(p)
        if 40 <= len(s) <= 320 and set(s) <= set("ACGU") and s not in known:
            new[key] = s
    return new


def identity(x, y):
    a = PairwiseAligner(
        mode="global",
        match_score=2,
        mismatch_score=-1,
        open_gap_score=-8,
        extend_gap_score=-1,
    )
    row = a.align(x, y)[0]
    return row.counts().identities / row.length


if __name__ == "__main__":
    new = candidates()
    print(
        len(new),
        len(set(new.values())),
        Counter(len(v) // 20 for v in set(new.values())),
    )


def select(new, bounds=(40, 60, 80, 100, 140, 321)):
    import numpy as np
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import coo_matrix

    seqs = sorted(set(new.values()))
    size = len(seqs)
    pairs = [
        (i, j)
        for i, x in enumerate(seqs)
        for j in range(i)
        if identity(x, seqs[j]) > 0.4
    ]
    rows = []

    def add(indices, lo, hi):
        rows.append((indices, lo, hi))

    for i in range(size):
        add([3 * i + k for k in range(3)], 0, 1)
    for i, j in pairs:
        for k in range(3):
            add([3 * i + k] + [3 * j + h for h in range(3) if h != k], 0, 1)
    for lo, hi in zip(bounds, bounds[1:]):
        for k in range(3):
            add([3 * i + k for i, s in enumerate(seqs) if lo <= len(s) < hi], 1, size)
    for k, target in enumerate((16, 6, 6)):
        add([3 * i + k for i in range(size)], target, [50, 18, 18][k])
    a, b = zip(*[(i, j) for i, (indices, _, _) in enumerate(rows) for j in indices])
    mat = coo_matrix((np.ones(len(a)), (a, b)), shape=(len(rows), size * 3))
    solve = milp(
        -np.tile([1.0, 1.02, 1.03], size),
        integrality=1,
        bounds=Bounds(0, 1),
        constraints=LinearConstraint(mat, [r[1] for r in rows], [r[2] for r in rows]),
        options={"time_limit": 30},
    )
    if solve.x is None:
        raise ValueError(solve.message)
    splits = {
        name: {k: s for k, s in new.items() if solve.x[seqs.index(s) * 3 + j] > 0.5}
        for j, name in enumerate(("train", "val", "test"))
    }
    check(splits, bounds)
    return splits


def check(splits, bounds):
    assert set(splits) == {"train", "val", "test"}
    for a, items in splits.items():
        for lo, hi in zip(bounds, bounds[1:]):
            if not any(lo <= len(s) < hi for s in items.values()):
                raise ValueError("empty length bin")
        for b, other in splits.items():
            if (
                a < b
                and max(
                    identity(x, y)
                    for x in set(items.values())
                    for y in set(other.values())
                )
                > 0.4
            ):
                raise ValueError("split identity")
