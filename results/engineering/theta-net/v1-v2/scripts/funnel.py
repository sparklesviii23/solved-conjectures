# (c) 2026 Vlad-Andrei Pomirleanu
"""Five contact stages, exact sample spaces and separate counts for all imposed edges."""

from collections import defaultdict
import numpy as np
from scipy.spatial.distance import cdist
from evaluation import control, contact_table

STAGES = ("proposals", "live", "plaques", "reached", "final")
EXTRA = ("imposed", "coaxial", "via_plaques","via_weld")
ALL = STAGES + EXTRA


def pack(mask):
    a = np.triu(mask, 12)
    return np.packbits(a[np.triu_indices(len(a), 12)], bitorder="little").tobytes().hex()


def unpack(n, data):
    a = np.zeros((n, n), bool)
    ids = np.triu_indices(n, 12)
    a[ids] = np.unpackbits(np.frombuffer(bytes.fromhex(data), np.uint8), bitorder="little")[
        : len(ids[0])
    ]
    if pack(a) != data:
        raise ValueError("Noncanonical support register")
    return a


def encode(block, order, sheet):
    if not np.array_equal(order, order.T) or not np.isin(order, np.arange(4)).all():
        raise ValueError("Patch labels")
    entry = lambda k: pack(order == k)
    return dict(
        proposals=pack(block["eligible"]),
        live=pack(block["active"]),
        patches=[entry(q) for q in range(1, 4)],
        coaxial=pack(block["weld"] > 0),
        sheet=sheet,
    )


def masks(row):
    coord = np.asarray(row["coordinates"], np.float64)
    n = len(coord)
    aux = row["aux"]
    a = {k: unpack(n, aux[k]) for k in ("proposals", "live", "coaxial")}
    patch = [unpack(n, h) for h in aux["patches"]]
    if len(patch) != 3 or np.max(np.sum(patch, axis=0)) > 1:
        raise ValueError("Patch membership")
    for take in patch:
        i, j = np.where(take)
        if len(i) and max(np.ptp(i), np.ptp(j)) > 2:
            raise ValueError("Patch radius")
    a["plaques"] = np.logical_or.reduce(patch)
    if np.any(a["plaques"] & ~a["live"]) or np.any(a["live"] & ~a["proposals"]):
        raise ValueError("Lost support")
    a["imposed"] = np.zeros_like(a["live"])
    for q in patch[: aux["sheet"]]:
        a["imposed"] |= q
    a["final"] = np.triu(cdist(coord, coord) < 8.0, 12)
    a["reached"] = a["final"] & a["imposed"]
    a["via_plaques"] = a["final"] & a["plaques"]
    a["via_weld"] = a["final"] & a["coaxial"]
    return a


def inventory(rows, examples):
    single = []
    grouped = defaultdict(list)
    for r, e in zip(rows, examples, strict=True):
        truth = np.triu(cdist(e["X"], e["X"]) < 8.0, 12)
        m = masks(r)
        single.append({k: control(m[k], truth) for k in ALL})
        grouped[r["source"]].append((m, truth))
    unique = []
    for group in grouped.values():
        m = group[0][0]
        if any(not np.array_equal(t[k], m[k]) for t, _ in group for k in ALL):
            raise ValueError("Repeated input")
        truth = np.logical_or.reduce([z for _, z in group])
        unique.append({k: control(m[k], truth) for k in ALL})
    reduce = lambda values: {k: contact_table([r[k] for r in values]) for k in ALL}
    return dict(entry=reduce(single), group=reduce(unique))
