# (c) 2026 Vlad-Andrei Pomirleanu
"""Uniform masked pair fields and four metric realizations."""

import numpy as np
from .tiles import tile, width, mul, sumall
from omega.model import initialize as original, count
from omega.config import Config
from omega.data import prepare, observed
from omega.transport import transport
from omega.flow import reversible
from omega.linalg import Woodbury, ridge_inverse
from omega.geometry import chebyshev
from omega.ops import rms
from omega.dyadic import gather
from .operators import (
    pivots,
    support,
    total,
    packets,
    scale,
    entries,
    energy,
    wells,
    volume,
    four_targets,
    collapse,
)


def initialize(seed=0):
    w = original(Config(), seed)
    for k in ("psi", "phi", "resonance", "mu", "condensed", "metric_bias", "views"):
        del w[k]
    rng = np.random.default_rng(seed + 875)
    for k, a, b in [("packet", 225, 17), ("contact", 128, 4), ("channel", 128, 80)]:
        w[k] = rng.normal(0, 0.15 / a**0.5, (a, b)).astype("f")
    assert 740000 <= count(w) <= 765000, count(w)
    return w


def preprocess(o, example, task="A", pad=True, schur=True):
    cfg = Config()
    obs = observed(example)
    b = prepare(obs, task, cfg)
    n = len(b["feats"])
    size = max(32, 1 << (n - 1).bit_length()) if pad and n <= 512 else n

    def extend(x, fill=0):
        return np.pad(
            x, [(0, size - len(x))] + [(0, 0)] * (x.ndim - 1), constant_values=fill
        )

    modes = b["modes"]
    cov = (modes.transpose(0, 2, 1) @ modes).reshape(n, 16)
    raw = np.column_stack([b["feats"], cov, b["parent_info"]]).astype("f")
    anchors = pivots(o, o.array(raw), n) if schur else np.arange(min(n, 24))
    bonds = {(i, int(j)) for i, row in enumerate(b["bonds"]) for j in row if j >= 0}
    edges = bonds | {tuple(map(int, e)) for e in obs["chords"]}
    idx = support(n, anchors, edges)
    rows = np.arange(n)[:, None]
    bond = np.zeros_like(idx, dtype=bool)
    chord = np.zeros_like(bond)
    for i, j in bonds:
        bond[i] |= idx[i] == j
    for i, j in obs["chords"]:
        chord[i] |= idx[i] == j
        chord[j] |= idx[j] == i

    def field(x):
        return extend(np.pad(x, ((0, 0), (0, 56 - x.shape[1]))))

    jumps = [extend(a) for a in b["jumps"]]
    for a in jumps:
        a[n:] = np.arange(n, size)
    while len(jumps) < (size - 1).bit_length():
        jumps.append(jumps[-1][jumps[-1]])
    anchor = np.pad(anchors, (0, 24 - len(anchors)))
    result = dict(
        task=task,
        raw=extend(raw),
        parent_info=extend(b["parent_info"]),
        cov=extend(b["cov"]),
        jumps=tuple(jumps),
        chain=np.pad(b["chain"], (0, size - n)),
        index=field(idx),
        bond=field(bond),
        chord=field(chord),
        valid=field(np.ones_like(bond)),
        live=np.arange(size) < n,
        piv=anchor,
        ap=np.arange(24) < len(anchors),
        radius=extend(b["radii"]),
        degree=extend((b["links"] >= 0).sum(1).astype("f")),
    )
    return o.convert(result)


def readout(o, x, w):
    return _linear(o, tile(o, x), w)[: len(x)]


def _linear(o, x, w):
    if o.is_torch:

        class Linear(o.xp.autograd.Function):
            @staticmethod
            def forward(ctx, a, b):
                ctx.save_for_backward(a, b)
                return a @ b

            @staticmethod
            def backward(ctx, g):
                a, b = ctx.saved_tensors
                return g @ b.T, total(o, a[:, :, None] * g[:, None, :], 0)

        return Linear.apply(x, w)

    @o.xp.custom_function
    def linear(a, b):
        return a @ b

    @linear.vjp
    def backward(primals, g, outputs):
        a, b = primals
        return g @ b.T, total(o, a[:, :, None] * g[:, None, :], 0)

    return linear(x, w)


def geometry_sum(o,x,axis):
    # The host vector kernel uses a different accumulation order from Metal.
    if not o.is_torch and o.device=='cpu':return total(o,x,axis)
    return x.sum(axis)


def forward(o, w, b, prior, training=False, sink=True, sheets=True, chiral=True):
    cfg = Config()
    xp = o.xp
    n = len(b["raw"])
    live = o.float(b["live"])
    size = live.sum()
    j = b["index"]
    i = o.ids(n)[:, None] + j * 0
    mask = o.float(b["valid"])
    used = mask * o.float(i != j)
    bond = o.float(b["bond"])

    def center(x):
        return (tile(o, x) - geometry_sum(o,tile(o, x * live[:, None]),0) / size)[:n] * live[
            :, None
        ]

    node = xp.tanh(tile(o, b["raw"]) @ w["node"] + w["node_bias"])
    node = rms(o, node + xp.tanh(node @ w["hidden"])) * tile(o, live)[:, None]
    for k in range(4):
        t = xp.tanh(mul(o, rms(o, node), w[f"site_in{k}"]) + w[f"site_bias{k}"])
        node = (node + 0.25 * mul(o, t, w[f"site_out{k}"])) * tile(o, live)[:, None]
    node = rms(o, node)[:n]
    tr = dict(b)
    if n < width(n):
        tr.update(
            cov=tile(o, b["cov"]),
            parent_info=tile(o, b["parent_info"]),
            jumps=tuple(o.cat((row, o.ids(width(n))[n:]), 0) for row in b["jumps"]),
        )
    _, pos = transport(o, tr, tile(o, node), w, cfg)
    pos = pos[:n]
    dist = xp.sqrt(((pos[:, None] - gather(o, pos, j)) ** 2).sum(-1) + 1e-4)
    gap = o.float(xp.abs(i - j))
    features = o.cat(
        (
            1 / (1 + dist),
            dist / (1 + dist),
            o.stack(
                (
                    bond,
                    o.float(b["chord"]),
                    gap / (gap + 8),
                    1 / (1 + gap),
                    xp.sin(gap),
                    xp.cos(gap),
                    o.float(i == j),
                    1 / (1 + dist.mean(-1)),
                )
            ),
        )
    )
    z = (
        (mul(o, node, w["left"]))[:, None]
        + gather(o, mul(o, node, w["right"]), j)
        + mul(o, features, w["pair_input"])
    ) * mask[..., None]
    piv = b["piv"]
    ap = o.float(b["ap"])
    anchor = gather(o, node, piv) * ap[:, None]
    block = o.eye(24) + anchor @ anchor.T / node.shape[1]
    eps = 0.0625 * o.clip(1 - 56 / size, 0.0, 1.0) + 1e-7
    inv = ridge_inverse(o, block, eps)
    for stage in range(2):
        h = rms(o, z[..., :64] + z[..., 64:])
        q = mul(o, h, w[f"pair{stage}"])
        a, c = q[..., :12], q[..., 12:24]
        pooled = (c * mask[..., None]).sum(1) / (mask.sum(1, keepdims=True) + 1e-6)
        tri = a * gather(o, pooled, j)
        q, k, v = q[..., 24:40], q[..., 40:56], q[..., 56:]
        att = o.softmax((q * k).sum(-1) * 0.25 - 1e5 * (1 - mask), 1)
        context = (att[..., None] * v).sum(1, keepdims=True) + v
        drive = (
            xp.tanh(h + mul(o, o.cat((tri, context)), w[f"mix{stage}"]))
            * mask[..., None]
        )
        params = [
            w[f"{key}{m}"]
            for m in range(stage * 2, stage * 2 + 2)
            for key in ("a", "b", "w", "c")
        ]
        z = reversible(o, tile(o, z), tile(o, drive), params, cfg)[:n] * mask[..., None]
        if stage == 0:
            pool = z.sum(1) / (mask.sum(1, keepdims=True) + 1e-6)
            logits = readout(o, o.cat((node, pool, b["degree"][:, None])), w["packet"])
            u = xp.sigmoid(logits[:, 0] - b["degree"]) * live
            factors = packets(
                o, u, xp.sigmoid(logits[:, 1:9]), xp.sigmoid(logits[:, 9:])
            )
            left, right = scale(o, u, *factors)
            scores = (
                entries(o, left, right, i.reshape(-1), j.reshape(-1)).reshape(n, 56)
                * used
            )
            scores = scores * (1 / (1 + dist * 0.1)).mean(-1) if sink else scores * 0
            z = z + scores[..., None] * w["channel"][:, 0]
    h = rms(o, z)
    pooled = h.sum(1) / (mask.sum(1, keepdims=True) + 1e-6)
    r = readout(o, pooled, w["readout"])
    mix = o.softmax(r[:, :8] + w["readout_bias"][:8])
    seed = center(geometry_sum(o,mix[..., None] * pos,1) + r[:, 8:11])
    chi = xp.tanh(tile(o, r[:, -1]) + w["readout_bias"][-1])[:n]
    head = mul(o, h, w["contact"]) + 0.05 * (mul(o, h, w["channel"])).reshape(
        n, 56, 4, 20
    ).mean(-1)
    head = 0.5 * (head + o.cat((mul(o, h, w["metric"]), head[..., 3:4])))
    p, short, long = wells(
        o, head.reshape(-1, 4), prior + xp.log1p(32 * scores.reshape(-1))
    )
    long = xp.exp(
        o.clip(xp.log(long) + 0.5 * xp.log1p(dist.mean(-1).reshape(-1)), -4.0, 8.0)
    )
    p = o.clip(p, 1e-6, 1 - 1e-6)
    pair = o.stack((i.reshape(-1), j.reshape(-1)))
    targets = four_targets(
        o, p * used.reshape(-1), short, long, pair, scores.reshape(-1), 0.01
    ).reshape(4, n, 56)
    weights = used * (0.2 + xp.sigmoid(head[..., 3]) + 2 * bond)
    link = 0.55 * b["chain"]
    zero = live[:1] * 0
    diag = 1 + 2 * weights.sum(1) + o.cat((zero, link), 0) + o.cat((link, zero), 0)
    U = live[:, None] * (mul(o, mul(o, node, anchor.T) / node.shape[1], inv))
    off = o.cat((-link, o.zeros((width(n) - n,))), 0) if width(n) > n else -link
    solve = Woodbury(o, tile(o, diag, 1), off, tile(o, U), ap * 0.1)
    radius = b["radius"][:, None] + b["radius"][j]
    idx = i.reshape(-1)
    end = j.reshape(-1)
    validq = o.float(b["chord"] & (j > i + 1)).reshape(-1)
    q0 = o.clip(idx, 0, n - 2)
    q1 = o.clip(end, 1, n - 1)

    def distance(x):
        delta = x[:, None] - gather(o, x, j)
        return delta, xp.sqrt((delta**2).sum(-1) + 0.01)

    def orient(x):
        vol = volume(o, x, q0, q1)
        return sumall(
            o, (((xp.tanh(vol * 0.01) - gather(o,chi,idx)) ** 2) * validq).reshape(n, 56)
        ) / (validq.sum() + 1)

    xs = []
    es = []
    for m in range(4 if sheets else 1):
        x = seed
        prev = seed
        for alpha, beta in chebyshev(3):
            delta, d = distance(x)
            residual = weights * (d - targets[m]) - used * (1 - bond) * o.clip(
                radius - d, 0.0, 100.0
            )
            g = geometry_sum(o,delta * (residual / d)[..., None],1)
            x, prev = center(x - alpha * solve(tile(o, g))[:n] + beta * (x - prev)), x
        if chiral:
            x = xp.where(orient(x) <= orient(-x), x, -x)
        _, d = distance(x)
        free = energy(o, d.reshape(-1), p, short, long, 0.6, 1.5).reshape(n, 56)
        strain = bond * (d - b["cov"][:, None] - b["cov"][j]) ** 2
        repel = used * (1 - bond) * o.clip(radius - d, 0.0, 100.0) ** 2
        e = sumall(o, free * used + strain + repel) / (used.sum() + 1e-6)
        xs.append(x)
        es.append(e + (0.1 * orient(x) if chiral else 0))
    energies = o.stack(es, 0)
    return dict(
        seed=seed,
        chi=chi,
        capacity=u,
        X=collapse(o, o.stack([tile(o, x) for x in xs], 0), energies, training, 0.1)[
            :n
        ],
        E=energies,
        P=p.reshape(n, 56),
        d0=long.reshape(n, 56),
        d1=short.reshape(n, 56),
        scores=scores,
        mask=used,
    )
