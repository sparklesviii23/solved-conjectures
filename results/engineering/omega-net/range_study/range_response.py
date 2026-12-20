"""Long-range response and post-fit measurements for the separate range study."""

import numpy as np


def contract(o, gap, residual, amplitude, prior, original, mask):
    """Continue the contracting branch in log length at fixed first derivative."""
    active = mask & (gap >= 12) & (residual < 0)
    # Bound the exponent well above binary32 underflow for the measured orders.
    factor = o.xp.exp(amplitude * o.clip(residual, -32.0, 0.0))
    return o.xp.where(active, prior * factor, original)


def collect_dense(n, index, mask, values):
    """Mean over all directed entries of the same unordered pair."""
    i = np.broadcast_to(np.arange(n)[:, None], index.shape)
    valid = mask.astype(bool) & (np.abs(i - index) >= 12)
    a = i[valid]
    b = index[valid]
    keys = np.minimum(a, b) * n + np.maximum(a, b)
    count = np.bincount(keys, minlength=n * n)
    total = np.bincount(keys, weights=np.asarray(values, dtype=float)[valid], minlength=n * n)
    return (count > 0).reshape(n, n), (total / np.maximum(count, 1)).reshape(n, n)


def audit(o, out, reference):
    """Use only the final selected outputs. No value enters the optimizer or checkpoint choice."""
    n = len(reference)
    ij = np.triu_indices(n, 12)
    truth = np.linalg.norm(reference[ij[0]].astype(float) - reference[ij[1]], axis=1) < 8
    aux = out["proposals"]
    coord = o.numpy(out["X"]).astype(float)
    xyz = np.linalg.norm(coord[ij[0]] - coord[ij[1]], axis=1)

    def table(entry, value, mask):
        return collect_dense(
            n, o.numpy(entry["index"]), o.numpy(entry[mask]), o.numpy(entry[value])
        )

    stored, lengths = table(out, "d", "mask")
    proposed, logits = table(aux, "logits", "allowed")

    def record(valid, measurement, limit, ascending=True):
        # Ties use lexical order of the undirected pair indices.
        order = np.argsort(measurement if ascending else -measurement, kind="stable")
        selected = order[valid[order]][:n]
        choice = valid & ((measurement < limit) if ascending else (measurement > limit))
        return dict(
            eligible=int(valid.sum()),
            available=int((valid & truth).sum()),
            calls=int(choice.sum()),
            hits=int((choice & truth).sum()),
            ranked=int(len(selected)),
            ranked_hits=int(truth[selected].sum()),
        )

    result = dict(
        metric=record(stored[ij], lengths[ij], 8),
        score=record(proposed[ij], logits[ij], 0, False),
        coordinates=record(np.ones(len(xyz), dtype=bool), xyz, 8),
    )
    if stored[ij].any():
        result["minimum"] = float(lengths[ij][stored[ij]].min())
    return result
