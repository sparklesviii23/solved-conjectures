# (c) 2026 Vlad-Andrei Pomirleanu
"""Compare every byte of the device input and prediction after target corruption."""

from dataclasses import is_dataclass, asdict
import hashlib
import numpy as np
from inputs import dataset, signature, SETS
from theta.model import initialize, preprocess, forward
from theta.loss import calibration


def packed(o, value):
    if is_dataclass(value):
        value = asdict(value)
    if isinstance(value, dict):
        return (
            b"{"
            + b"".join(k.encode() + b"=" + packed(o, v) for k, v in sorted(value.items()))
            + b"}"
        )
    if isinstance(value, tuple):
        return b"(" + b"".join(packed(o, v) for v in value) + b")"
    if hasattr(value, "dtype"):
        arr = o.numpy(value)
        if not np.isfinite(arr).all():
            raise ValueError("Nonfinite value")
        return str((arr.dtype, arr.shape)).encode() + b"|" + arr.tobytes()
    return repr(value).encode() + b";"


def check(o, task, ex, w, prior):
    rng = np.random.default_rng(2026)
    y = ex["X"]
    changed = [ex, dict(ex, X=rng.permutation(y)), dict(ex, X=np.full_like(y, np.nan))]
    if task in ("R1", "Scratch"):
        x = ex["feats"].copy()
        x[:, 4:] = np.nan
        changed.append(dict(feats=x, chords=None, M=None, X=None))
    hashes = []
    base = None
    for item in changed:
        data = preprocess(o, item, task)
        result = forward(o, w, data, prior)
        raw = packed(o, data), packed(o, result)
        if hashes and raw != base:
            raise ValueError("Target-dependent observation path")
        base = raw
        hashes.append([hashlib.sha256(v).hexdigest() for v in raw])
    return dict(
        n=len(y),
        source=signature(ex, task),
        bytes=[len(v) for v in base],
        sha256=hashes,
        changed_bits=0,
    )


def scramble(o, extended=False):
    w = o.convert(initialize(0))
    log = {}
    for task in SETS:
        values = dataset(task)
        bias = calibration(values["train"])["logit"]
        entries = values["val"]
        ordered = sorted(entries, key=lambda r: len(r["X"]))
        rows = [values["train"][0], ordered[0], ordered[-1]]
        if task == "A":
            from scaledata import make

            ex = make(600)
            ex["X"] = np.zeros((600, 3), np.float32)
            rows = [ordered[0], ordered[-1], ex]
        if extended and task in ("R1","Scratch"):
            from words import planted
            for n in ((301,600) if task=="R1" else (512,)):
                ex = planted(n)
                ex["X"] = np.arange(3*n,dtype=np.float32).reshape(n,3)
                rows.append(ex)
        log[task] = [check(o, task, e, w, bias) for e in rows]
    return log
