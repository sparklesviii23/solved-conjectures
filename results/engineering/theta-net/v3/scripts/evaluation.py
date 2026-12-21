# (c) 2026 Vlad-Andrei Pomirleanu
"""Registered coordinate scores and count-matched, finite-population controls."""

from collections import defaultdict
import math
import numpy as np
from omega.scoring import score, dmat
from inputs import signature


def public_name(task):
    return "R1" if task == "Scratch" else task


def numbers(row):
    return {k: (v.item() if isinstance(v, np.generic) else v) for k, v in row.items()}


def control(calls, truth):
    # A single random set is compared with all pairs of one labeled input.
    n = len(calls)
    eligible = max(n - 11, 0) * max(n - 12, 0) // 2
    positives = int(truth.sum())
    q = int(calls.sum())
    h = int((calls & truth).sum())
    if not (0 <= h <= min(positives, q) <= max(positives, q) <= eligible):
        raise ValueError("Invalid pair table")
    none = (
        math.prod((eligible - q - i) / (eligible - i) for i in range(positives))
        if q + positives <= eligible
        else 0.0
    )
    return dict(
        hits=h,
        calls=q,
        fp=q - h,
        pairs=positives,
        eligible=eligible,
        uniform_hits=q * positives / max(1, eligible),
        uniform_any=1.0 - none,
    )


def score_one(task, points, e):
    # Normalize strides before reduction and before the coordinate archive round trip.
    x = np.ascontiguousarray(points, dtype=np.float64)
    y = e["X"].astype(float)
    n = len(y)
    if x.shape != (n, 3) or not np.isfinite(x).all():
        raise ValueError("Invalid coordinate array")
    result = numbers(score(public_name(task), x, e))
    if task != "D":
        z = x - x.mean(0)
        t = y - y.mean(0)
        u, _, v = np.linalg.svd(z.T @ t)
        rot = u @ v
        improper = bool(np.linalg.det(rot) < 0)
        result["reflected"] = improper
        result["orthogonal_rmsd"] = float(np.sqrt(((z @ rot - t) ** 2).sum() / n))
        if improper:
            u[:, -1] *= -1
        result["rigid_rmsd"] = float(np.sqrt(((z @ u @ v - t) ** 2).sum() / n))
        if not math.isclose(
            result["rmsd"],
            result["orthogonal_rmsd" if task == "A" else "rigid_rmsd"],
            rel_tol=1.0e-10,
            abs_tol=1.0e-11,
        ):
            raise ValueError("Alignment convention")
        dp, dt = dmat(x), dmat(y)
        diff = abs(dp - dt)
        result["mae"] = float(diff[np.triu_indices(n, 1)].mean())
        if task != "R2":
            result["bond"] = float(np.diag(diff, 1).mean())
        keep = (dt < 15.0) & (~np.eye(n, dtype=bool))
        agreement = float(np.mean([(diff[keep] < tau).mean() for tau in (0.5, 1.0, 2.0, 4.0)]))
        if "agreement" in result and result["agreement"] != agreement:
            raise ValueError("Agreement check")
        result["agreement"] = agreement
        if task != "A":
            table = control(np.triu(dp < 8.0, 12), np.triu(dt < 8.0, 12))
            for k in ("hits", "pairs"):
                if result.get(k, table[k]) != table[k]:
                    raise ValueError("Disagreement on contact set")
            result.update(table)
    if not np.isfinite(list(result.values())).all():
        raise ValueError("Nonfinite score")
    return result


def group_by_input(task, records, examples):
    grouped = defaultdict(list)
    for row, e in zip(records, examples, strict=True):
        if row["source"] != signature(e, task):
            raise ValueError("Input mismatch")
        grouped[row["source"]].append((row, e))
    unique = []
    for key, items in sorted(grouped.items()):
        coords = items[0][0]["coordinates"]
        if any(row["coordinates"] != coords for row, _ in items):
            raise ValueError("Repeated input changed")
        calls = np.triu(dmat(coords) < 8.0, 12)
        truth = np.logical_or.reduce([np.triu(dmat(e["X"]) < 8.0, 12) for _, e in items])
        unique.append(dict(source=key, entries=len(items), **control(calls, truth)))
    return unique


def contact_table(rows):
    if not rows:
        raise ValueError("Empty group")
    result = {k: sum(r[k] for r in rows) for k in ("hits", "pairs", "calls", "fp", "eligible")}
    h, a, f = (result[k] for k in ("hits", "pairs", "calls"))

    def ratio(x, y):
        return x / y if y else None

    u = math.fsum(r["uniform_hits"] for r in rows)
    b = math.fsum(r["uniform_any"] for r in rows)
    result.update(
        cases=len(rows),
        with_hits=sum(r["hits"] > 0 for r in rows),
        precision=ratio(h, f),
        recall=ratio(h, a),
        f1=ratio(2 * h, a + f),
        uniform_hits=u,
        uniform_any=b,
        uniform_precision=ratio(u, f),
        uniform_recall=ratio(u, a),
        uniform_f1=ratio(2 * u, a + f),
    )
    return result


def class_summary(rows):
    keys = (
        "rmsd",
        "agreement",
        "mae",
        "bond",
        "overlap",
        "reflected",
        "tm",
        "contacts",
        "dist",
        "sq",
        "orthogonal_rmsd",
        "rigid_rmsd",
    )
    metrics = {
        k: float(np.mean([row["scores"][k] for row in rows]))
        for k in keys
        if k in rows[0]["scores"]
    }
    if "called" in metrics:
        raise ValueError("Use pooled contact counts")
    return metrics
