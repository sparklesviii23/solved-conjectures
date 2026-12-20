# (c) 2026 Vlad-Andrei Pomirleanu
"""Absolute errors on matched live sites and every trainable tensor."""

from compare import capture
from omega.runtime import setup
from xi.observations import host
from xi.model import initialize
from xi.trunk import count
import numpy as np
import sys, json


def example(n):
    rng = np.random.default_rng(791 + n)
    features = rng.normal(size=(n, 20)).astype("f") * 0.3
    features[:, 13] = 0
    return dict(
        feats=features,
        chords=np.array([(1, n - 3), (2, n - 4), (5, n - 9)], np.int32),
        M=rng.normal(size=(64, n, 4)).astype("f"),
        X=rng.normal(size=(n, 3)).astype("f"),
    )


def compare_live(a, b, n):
    if set(a) != set(b):
        raise ValueError("keys")
    errors = {}
    for k, v in a.items():
        w = b[k]
        if not (k.startswith("g_") or k in ("loss", "E")):
            v, w = v[:n], w[:n]
            if k in ("distances",) or (
                n <= 64 and k in ("index", "mask", "d0", "d1", "scores", "tropical", "P", "bond")
            ):
                v, w = v[:, :n], w[:, :n]
        if v.shape != w.shape:
            raise ValueError((k, v.shape, w.shape))
        errors[k] = float(np.max(np.abs(v.astype("d") - w)))
    if not np.isfinite(list(errors.values())).all():
        raise ValueError("invalid output")
    return errors


def measure(o, n):
    e = example(n)
    w = initialize()
    assert 740000 <= count(w) <= 765000

    def run(e, pad=True, explicit=False):
        h = host(e, pad=pad)
        b = o.convert(h)
        y = o.array(np.pad(e["X"], ((0, len(b["raw"]) - n), (0, 0))))
        return h, capture(o, b, w, y, -1.0, explicit=explicit)

    a, z = run(e)
    _, unpadded = run(e, False)
    result = dict(padding=compare_live(z, unpadded, n))
    if n <= 64:
        _, explicit = run(e, True, True)
        result["duality"] = compare_live(z, explicit, n)
    corrupted = dict(e, X=e["X"][::-1].copy() * 13.0)
    h, swapped = run(corrupted)
    result["scramble"] = (
        a.keys() == h.keys()
        and all(
            (v.tobytes() == h[k].tobytes() if isinstance(v, np.ndarray) else v == h[k])
            for k, v in a.items()
        )
        and all(
            z[k].tobytes() == swapped[k].tobytes()
            for k in z
            if not k.startswith("g_") and k != "loss"
        )
    )
    return result


def run(engine):
    o = setup(engine)
    return {str(n): measure(o, n) for n in (20, 32, 48, 57, 81)}


if __name__ == "__main__":
    print(json.dumps(run(sys.argv[1]), allow_nan=False))
