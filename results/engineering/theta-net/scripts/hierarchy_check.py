# (c) 2026 Vlad-Andrei Pomirleanu
"""Reference algebra for observed crosses and separately supplied factors."""

from dataclasses import replace
import numpy as np
from theta.config import Config
from theta.multigrid import decompose, restricted, small_plan, plan
from theta.sheaf import contractions
from theta.observations import schur


def materialize(u, v, x, y):
    # Factors have shape (order, channels, rank).
    full = u.swapaxes(0, 1) @ v.transpose(1, 2, 0)
    if x is not None:
        for i in range(0, len(u), 64):
            cut = slice(i, i + 64)
            full[:, cut, cut] += x[cut].swapaxes(0, 1) @ y[cut].transpose(1, 2, 0)
    return full


def relative(y, x):
    if not (np.isfinite(x).all() and np.isfinite(y).all()):
        raise ArithmeticError("Nonfinite matrix")
    return float(np.linalg.norm(x - y) / np.linalg.norm(x))


def oracle(o, n, p=8, l=4):
    cfg = replace(Config(), pivots=p, local_pivots=l)
    rng = np.random.default_rng([343, n, p, l])
    layout = replace(cfg.layout(n), folded=False)
    node = rng.normal(size=(n, 48)).astype("f")
    ids = schur(node, p)
    graph = {(i, i + 1) for i in range(n - 1)} | {(i, i + 65) for i in range(n - 65)}
    meta, i, j, nbr, valid = small_plan(node, layout, ids, graph, set())
    s = plan(o, o.convert(dict(meta, piv=ids, nbr=nbr, layout=layout)))
    z = (rng.standard_normal((n, layout.slots, 8)).astype("f") * valid[..., None]).astype("f")
    zt = o.array(z)
    u, v, x, y, r, _ = decompose(o, zt, s, cfg, contractions(o, s, cfg)[0])
    from_host = lambda w: None if w is None else o.numpy(w).astype("d")
    dense = materialize(*(from_host(w) for w in (u, v, x, y)))
    m, h = np.nonzero(nbr >= 0)
    dense[:, m, nbr[m, h]] += o.numpy(r)[m, h].T
    interp = float(np.max(abs(dense[:, m, nbr[m, h]].T - z[m, 2 * layout.a + h])))
    expected = (dense[:4] @ dense[4:].swapaxes(1, 2))[:, i, j].transpose(1, 2, 0)
    result = o.numpy(restricted(o, zt[..., :4], zt[..., 4:], s, cfg))
    valid3 = valid[..., None]
    return dict(
        order=n,
        global_rank=p,
        local_rank=l,
        live=int(valid.sum()),
        foreign=int((m // 64 != nbr[m, h] // 64).sum()),
        interpolation=interp,
        error=relative(result * valid3, expected * valid3),
    )


def hidden_entry():
    # A missing non-anchor entry in the first block cannot be inferred.
    n = 128
    take = np.zeros((n, n), bool)
    take[:8, :] = True
    take[:, :8] = True
    for start in range(0, n, 64):
        take[start : start + 4, start : start + 64] = True
        take[start : start + 64, start : start + 4] = True
    i, j = np.indices((n, n))
    take |= abs(i - j) <= 6
    a = np.ones((n, n), np.float32)
    b = a.copy()
    b[27, 39] += 1
    assert not take[27, 39] and np.array_equal(a[take], b[take])
    return dict(
        order=n,
        row=27,
        column=39,
        rank=int(np.linalg.matrix_rank((b - a)[:64, :64])),
        same_samples=True,
        product_gap=float(np.linalg.norm(a @ a.T - b @ b.T)),
    )


def skeleton(a, piv):
    # The caller supplies noiseless rank-revealing crosses for this identity.
    w = a[np.ix_(piv, piv)]
    return np.linalg.solve(w.T, a[:, piv].T).T @ a[piv, :]


def planted(seed=7, n=2048, noise=0.001, p=8):
    """Two independent block fields with sparse off-diagonal connections."""
    from scipy.linalg import qr

    rng = np.random.default_rng(seed)
    q = np.arange(n)
    edges = (q, (q + 8 * 64 + 11) % n)
    true = []
    flat = []
    levels = []
    exact = []
    for trial in range(2):
        u = rng.normal(size=(n, 8)) / np.sqrt(8)
        v = u + 0.12 * rng.normal(size=u.shape)
        # One common set of observed anchors per operand.
        picks = qr(u.T, mode="economic", pivoting=True)[2][:8]
        x = rng.normal(size=(n, 4))
        y = x + 0.07 * rng.normal(size=x.shape)
        x[picks] = 0
        y[picks] = 0
        clean = materialize(u[:, None], v[:, None], x[:, None], y[:, None])[0]
        a = clean + rng.standard_normal(clean.shape) * noise
        direction = rng.normal(size=n)
        a[edges] += direction
        clean[edges] += direction
        # The sampled external edges are disjoint from the anchor crosses.
        mask = ~(np.isin(q, picks) | np.isin(edges[1], picks))
        support = (edges[0][mask], edges[1][mask])
        a[edges[0][~mask], edges[1][~mask]] -= direction[~mask]
        clean[edges[0][~mask], edges[1][~mask]] -= direction[~mask]
        f = skeleton(a, picks)
        f[support] = a[support]
        h = skeleton(a, picks[:p])
        r = skeleton(clean, picks)
        for start in range(0, n, 64):
            cut = slice(start, start + 64)
            loc = qr(x[cut].T, mode="economic", pivoting=True)[2][:4]
            for data, pred in ((a, h), (clean, r)):
                pred[cut, cut] += skeleton(data[cut, cut] - pred[cut, cut], loc)
        h[support] = a[support]
        r[support] = clean[support]
        exact.append(relative(r.astype("f"), clean.astype("f")))
        true.append(a.astype("f"))
        flat.append(f.astype("f"))
        levels.append(h.astype("f"))
    baseline = true[0] @ true[1].T
    err = relative(flat[0] @ flat[1].T, baseline)
    better = relative(levels[0] @ levels[1].T, baseline)
    return dict(
        seed=seed,
        n=n,
        pivots=p,
        noise=noise,
        exact=max(exact),
        flat=err,
        hierarchical=better,
        ratio=err / better,
        rank_ceiling=p + 4 * ((n + 63) // 64),
    )


def supplied(o, seed=70, n=193):
    """Verify the factor identity on a nonsymmetric example with arbitrary residuals."""
    from scipy.sparse import csr_matrix, block_diag

    rng = np.random.default_rng(seed)
    u, v, x, y = [rng.normal(size=(n, r)).astype("f") for r in (8, 8, 4, 4)]
    i, j = rng.integers(n, size=(2, 7 * n))
    r = csr_matrix((rng.normal(size=len(i)).astype("f"), (i, j)), shape=(n, n))
    blocks = block_diag([x[t : t + 64] @ y[t : t + 64].T for t in range(0, n, 64)], format="csr")
    a = materialize(u[:, None], v[:, None], x[:, None], y[:, None])[0] + r.toarray()
    b = rng.normal(size=(n, 9)).astype("f")
    out = o.array(u) @ (o.array(v).T @ o.array(b)) + o.array((blocks + r) @ b)
    return relative(o.numpy(out), a @ b)
