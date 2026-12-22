# (c) 2026 Vlad-Andrei Pomirleanu
"""Native observations, landmark distances and bounded-rank inverse filtering."""

import ctypes as ct
from functools import lru_cache
from pathlib import Path
import numpy as np


@lru_cache(maxsize=1)
def library():
    lib = ct.CDLL(str(Path(__file__).resolve().parents[2] / "native/prep.dylib"))
    addr = ct.c_void_p
    num = ct.c_int
    lib.prepare_v2.argtypes = [num] * 5 + [addr, addr, addr, num, addr, num, addr]
    lib.prepare_v2.restype = num
    lib.pivots_v2.argtypes = [num, num, addr, addr]
    lib.pivots_v2.restype = num
    return lib


def schur(features, count):
    x = np.require(features, np.float32, ["C", "A"])
    if x.ndim != 2 or x.shape[1] != 48 or not np.isfinite(x).all() or not 1 <= count <= 8:
        raise ValueError("Invalid feature block")
    out = np.empty(count, np.int32)
    if library().pivots_v2(len(x), count, x.ctypes.data, out.ctypes.data):
        raise ValueError("Invalid rank")
    return out


def _pairs(edges, n):
    pairs = np.asarray(edges)
    if pairs.size == 0:
        return np.empty((0, 2), np.int32)
    if (pairs.ndim != 2 or pairs.shape[1] != 2 or pairs.dtype.kind not in "iu"
            or pairs.min() < 0 or pairs.max() >= n or np.any(pairs[:, 0] == pairs[:, 1])):
        raise ValueError("Invalid pair")
    return np.ascontiguousarray(np.sort(pairs, axis=1), np.int32)


def large(feats, samples, chords, cfg, ribbon=False, initial=None, extra=(), audit=False, cut=None):
    x = np.require(feats, np.float32, ["C", "A"])
    n = len(x)
    layout = cfg.layout(n)
    if n <= 512 or x.shape != (n, 20) or not np.isfinite(x).all():
        raise ValueError("Invalid observation")
    m, p, k, l = layout.slots, layout.p, layout.k, layout.local
    h, leaves = p + l + k, (n + 63) // 64
    raw = np.require(samples, np.float32, ["C", "A"])
    if raw.shape != ((n, 64, 4) if ribbon else (64, n, 4)):
        raise ValueError("Invalid field shape")
    # Reduce directly on the input. Avoid a field-size boolean temporary.
    if not (np.isfinite(raw.min()) and np.isfinite(raw.max())):
        raise ValueError("Nonfinite field")
    links, more = _pairs(chords, n), _pairs(extra, n)
    if ribbon:
        initial = np.require(initial, np.float32, ["C", "A"])
        if initial.shape != (n, 3) or not np.isfinite(initial).all():
            raise ValueError("Invalid embedding")
    spec = (
        ("node", "f", (n, 48)), ("modes", "f", (n, 64, 4)), ("piv", "i", (p,)),
        ("lp", "i", (leaves, l)), ("lv", "?", (leaves, l)), ("free", "?", (n,)),
        ("nbr", "i", (n, k)), ("valid", "?", (n, m)), ("col", "i", (n, h)),
        ("keep", "?", (n, h)), ("parents", "i", (n,)), ("stars", "i", (n, 3)),
        ("star_valid", "?", (n,)), ("initial", "f", (n, 3)), ("bond", "?", (n, h)),
        ("local", "f", (n, h)), ("prior", "f", (n, h)), ("edge", "f", (n, m, 24)),
        ("inject", "f", (n, m, 4)), ("z", "f", (n, p)), ("c", "f", (p, n)),
        ("diag", "f", (n,)), ("off", "f", (n-1,)), ("paths", "i", (p, n)),
        ("kind", "i", (n, h)), ("run", "i", (n,)),
    )
    b = {key: np.empty(shape, dtype) for key, dtype, shape in spec}
    if ribbon:
        if cut is None or cut.shape!=(n,4) or not np.isfinite(cut).all():
            raise ValueError("Invalid ribbon basis")
        b.update(initial=initial, modes=raw)
        b["node"][:,40:44] = cut
    pointers = (ct.c_void_p * len(b))(*(v.ctypes.data for v in b.values()))
    status = library().prepare_v2(n, p, l, k, int(ribbon), x.ctypes.data, raw.ctypes.data,
                                  links.ctypes.data, len(links), more.ctypes.data, len(more), pointers)
    if status or not np.isfinite(b["initial"]).all():
        raise ValueError("Invalid native preparation")
    b["wood"] = (np.empty((0, 0), "f"), *(b.pop(key) for key in ("z", "c", "diag", "off")))
    b.update(layout=layout, task="R1" if ribbon else "A", chiral=cfg.screw, cavity=cfg.cavity)
    if not audit:
        for key in ("paths", "run", "kind"):
            b.pop(key)
    return b
