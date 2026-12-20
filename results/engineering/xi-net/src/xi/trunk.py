# (c) 2026 Vlad-Andrei Pomirleanu
"""Four conditional Hamiltonian stages with row attention and two triangle directions."""

import numpy as np
from omega.config import Config
from omega.flow import reversible as reference_shear
from omega.ops import rms as reference_rms, chunks
from omega.projection import project
from .algebra import bidirectional, cols, edge, transpose, topology
from .tiles import tile, width, square, cut, scalar_rows
from .junction import initial, update, gather_pairs
from .observations import RANK, FIXED


def reversible(o, h, drive, params, cfg):
    if o.device == "cuda":
        from .kernels import shear

        if len(h) > 512:
            from dataclasses import replace

            # Tile by complete edge records. The grid exponents remain global.
            z = h.reshape(-1, h.shape[-1])
            v = drive.reshape(-1, drive.shape[-1])
            return shear(o, z, v, params, replace(cfg, chunk=2**20)).reshape(h.shape)
        return shear(o, h, drive, params, cfg)
    return reference_shear(o, h, drive, params, cfg)


def rms(o, x):
    if o.device == "cuda":
        from .kernels import Normalize

        return Normalize.apply(x)
    return reference_rms(o, x)


C = 16
D = 256
LAYERS = 4
CFG = Config(width=C // 2, expansion=4, heads=2, head_dim=8, chunk=2048, depth=4)


def initialize(seed=0):
    rng = np.random.default_rng(seed)
    w = {}

    def add(key, a, b, scale=1.0):
        w[key] = (rng.normal(size=(a, b)) * (scale / np.sqrt(a))).astype("f")

    add("node", 48, D)
    add("opm", 16, C, 0.65)
    add("bands", 8, C, 0.5)
    add("wave", D, 2 * RANK * C, 0.28)
    add("sample", 64, RANK)
    add("site", D, C * 2, 0.4)
    for k in range(LAYERS):
        add(f"expand{k}", D, 280)
        add(f"contract{k}", 280, D, 0.55)
        add(f"factor{k}", C, 2, 0.6)
        add(f"left{k}", 32, 16, 0.5)
        add(f"right{k}", 32, 16, 0.5)
        # A shared orthonormal compression starts as an orthogonal projector.
        basis = np.linalg.qr(w[f"left{k}"].astype(np.float64))[0].astype("f")
        w[f"left{k}"] = basis
        w[f"right{k}"] = basis.copy()
        add(f"lines{k}", 2, C, 0.24)
        add(f"pair{k}", C, 2 + 3 * C, 0.6)
        add(f"summary{k}", 2 * C, 2 * C, 0.75)
        add(f"drive{k}", C + 2, C // 2)
        add(f"kick{k}", C // 2, C // 2, 0.6)
        add(f"drift{k}", C // 2, 2 * C, 0.8)
        w[f"potential{k}"] = np.zeros(C // 2, "f")
        w[f"kinetic{k}"] = np.zeros(2 * C, "f")
    add("gate", D + C + 1, 25, 0.75)
    add("tight", C, 1, 0.6)
    add("context", D + C, 6, 0.22)
    add("heads", C, 13, 0.24)
    add("mode", 4, 5, 0.05)
    add("inject", 2, C, 0.25)
    return w


def count(w):
    return sum(int(np.prod(tuple(v.shape))) for v in w.values())


def sample_basis(modes):
    """Four blocks of rank sixteen. The full basis remains available at every depth."""
    return modes.swapaxes(1, 2).reshape(len(modes), 4, 4, RANK)


def sample_waves(o, modes):
    """Four exchangeable rank-16 terms for all sixteen sample channels."""
    n = len(modes)
    basis = sample_basis(modes)

    def term(a):
        left = o.xp.broadcast_to(a[:, :, None, :], (n, 4, 4, RANK))
        right = o.xp.broadcast_to(a[:, None, :, :], (n, 4, 4, RANK))
        return tuple(v.reshape(n, C, RANK).swapaxes(0, 1) for v in (left, right))

    return tuple(term(basis[:, :, i]) for i in range(4))


def opm(o, modes, j):
    """The sixteen sample products on a restricted edge list."""
    n, k = j.shape
    if o.device == "cuda" and n > 512:
        from .kernels import sample_blocks

        return sample_blocks(modes, j)

    def section(sl):
        a = modes[sl].swapaxes(-1, -2)[:, None]
        return (a @ modes[j[sl]]).reshape(-1, k, 16)

    if n <= 512:
        return section(slice(None))
    return o.collect(section(sl) for sl in chunks(n, 512))


def factors(o, b, node, w):
    n = len(node)
    # The input sample map has four rank-16 blocks per channel.
    basis = sample_basis(tile(o, b["modes"]))
    samples = (basis.reshape(-1, 4, 64) @ w["sample"])[:n]
    base = (tile(o, node) @ w["wave"])[:n].reshape(n, 2, RANK, C)
    l = samples[:, :, None, :] + o.zeros((1, 1, 4, 1))
    r = samples[:, None, :, :] + o.zeros((1, 4, 1, 1))
    return (
        *((base[:, i] + x.reshape(n, C, RANK).swapaxes(1, 2)) * 0.25 for i, x in enumerate((l, r))),
        samples,
    )


def pair_fields(o, b, s, slots):
    return tuple(
        gather_pairs(o, b[k], slots) if not s.layout.dense else b[k]
        for k in ("path", "edge", "bond")
    )


def initial_state(o, b, s, node, w):
    n = len(node)
    dense = n <= 64
    j = s.nbr
    slots = j if n <= 512 else o.xp.broadcast_to(o.ids(FIXED)[None, :], j.shape)
    path, link, bond = pair_fields(o, b, s, slots)
    i = o.ids(n)[:, None]
    d = o.float(o.xp.abs(i - j))
    features = o.stack(
        (
            bond,
            link,
            1.0 / (1.0 + d),
            d / (12.0 + d),
            path / (4.0 + path),
            1.0 / (1.0 + path),
            o.float(i < j),
            o.float(i == j),
        )
    )
    samples = b["opm"] if dense else opm(o, b["modes"], j)
    site = (tile(o, node) @ w["site"])[:n]
    left = site[:, :C][:, None]
    right = cols(o, site[:, C:], s)

    def lift(x, key):
        matrix = square(o, x) if dense else tile(o, x)
        return project(o, matrix, w[key])[:n, : j.shape[1]]

    h = lift(samples, "opm") + lift(features, "bands") + left + right
    return o.xp.tanh(h) * o.float(s.valid)[..., None]


def attention(o, s, u, summary):
    n, k = u.shape[:2]
    xp = o.xp

    def part(sl):
        qkv = u[sl].reshape(-1, k, 3, 2, C // 2)
        q, key, v = [qkv[:, :, i].swapaxes(1, 2) for i in range(3)]
        extra = summary[sl].reshape(-1, RANK, 2, 2, C // 2)
        a = o.cat((key, extra[:, :, 0].swapaxes(1, 2)), 2)
        b = o.cat((v, extra[:, :, 1].swapaxes(1, 2)), 2)
        valid = o.cat((o.float(s.valid[sl]), o.zeros((q.shape[0], RANK)) + 1.0))
        mask = (valid[:, None, None, :] - 1.0) * 1e8
        y = o.attention(q, a, b, mask)
        return y.swapaxes(1, 2).reshape(-1, k, C)

    chunk = 8192 if o.device == "cuda" else 1024
    if n <= chunk:
        return part(slice(None))
    return o.collect(part(sl) for sl in chunks(n, chunk))


def _layer(o, s, h, l, r, w, t, rescue=True):
    xp = o.xp
    k = h.shape[1]
    mask = o.float(s.valid)[..., None]
    # The pair and factor projections are different charts. Restore the exact
    # value of each nonlinear gate on the incidence set by its defect.
    v = project(o, rms(o, h), w[f"pair{t}"])
    gate = xp.tanh(v[..., :2]) * (0.65 * mask)
    a, b = [(0.065 * xp.tanh(rms(o, x) @ w[f"factor{t}"])).swapaxes(1, 2) for x in (l, r)]
    jet = bidirectional(
        o, s, gate[:, :, :1], gate[:, :, 1:], a, b, w[f"left{t}"], w[f"right{t}"], rescue
    )
    size = 1.0 + o.float(s.valid).sum(1)
    product = jet.value(o, s) * xp.rsqrt(size[:, None, None])
    lift = w[f"lines{t}"]
    l = l + jet.l.swapaxes(1, 2) @ lift
    r = r + jet.r.swapaxes(1, 2) @ lift
    summary = o.cat((l, r)) @ w[f"summary{t}"]
    mixed = attention(o, s, v[..., 2:], summary)
    drive = xp.tanh(project(o, o.cat((mixed, product)), w[f"drive{t}"])) * mask
    params = tuple(w[f"{key}{t}"] for key in ("kick", "potential", "drift", "kinetic"))
    z = reversible(o, h, drive, params, CFG)
    return z * mask, l, r


def stage(o, s, h, l, r, w, t, rescue=True):
    n = len(h)
    m = width(n)
    if n > 512 and o.device == "metal":
        run = o.xp.checkpoint(lambda h, l, r, weights: _layer(o, s, h, l, r, weights, t, rescue))
        return run(h, l, r, w)
    if n == m:
        return _layer(o, s, h, l, r, w, t, rescue)
    # The compact graph retains only its N rows between kernels.
    if n <= 64:
        idx = o.xp.broadcast_to(o.ids(m)[None, :], (m, m))
        mask = square(o, s.valid)
        pairs = square(o, h)
    else:
        idx = tile(o, s.nbr)
        mask = tile(o, s.valid)
        pairs = tile(o, h)
    support = topology(o, idx, mask, s.layout.dense)
    z, a, b = _layer(o, support, pairs, tile(o, l), tile(o, r), w, t, rescue)
    return z[:n, : h.shape[1]], a[:n], b[:n]


def trunk(o, w, b, explicit=False, promotion=True, rescue=True):
    n = len(b["raw"])
    node = o.xp.tanh(tile(o, b["raw"]) @ w["node"])
    for k in range(LAYERS):
        t = o.xp.tanh(rms(o, node) @ w[f"expand{k}"])
        node = node + t @ w[f"contract{k}"]
    node = rms(o, node)[:n] * o.float(b["live"])[:, None]
    l, r, sketch = factors(o, b, node, w)
    s = initial(o, b, explicit)
    h = initial_state(o, b, s, node, w)
    for k in range(LAYERS):
        if k == 2:
            s, slots, mass, trop, u = update(o, b, s, h, node, w, promotion)
            if len(h) > 64:
                j = s.nbr[:, FIXED:]
                new = (l[:, None] * cols(o, r, s)[:, FIXED:]).sum(2) + project(
                    o, tile(o, opm(o, b["modes"], j)), w["opm"]
                )[:n]
                h = o.cat((h, new), 1)
            pack = square if n <= 64 else tile
            extra = o.stack(
                (
                    o.xp.tanh(pack(o, mass) * o.float(b["live"]).sum()),
                    1.0 / (1.0 + o.clip(pack(o, trop), 0.0, 128.0)),
                )
            )
            h = (h + project(o, extra, w["inject"])[:n, : h.shape[1]]) * o.float(s.valid)[..., None]
        h, l, r = stage(o, s, h, l, r, w, k, rescue)
    pooled = scalar_rows(o, h) / (1.0 + o.float(s.valid).sum(1, keepdims=True)) + 0.25 * (
        l + r
    ).sum(1)
    context = (tile(o, o.cat((node, pooled))) @ w["context"])[:n]
    z = square(o, h) if n <= 64 else tile(o, h)
    read = project(o, rms(o, z), w["heads"])[:n, : h.shape[1]]
    # Calibrate the compressed chart against the exact self-edge values.
    self_mask = o.float((s.nbr == o.ids(n)[:, None]) & s.valid)
    target = scalar_rows(o, h * self_mask[..., None])
    gap = ((l * r).sum(1) - target) * o.float(b["live"])[:, None]
    return s, slots, context, read, mass, trop, u, sketch, gap
