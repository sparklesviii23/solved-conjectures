# (c) 2026 Vlad-Andrei Pomirleanu
"""Input, state and spatial evidence for a reciprocal change of support."""

from .dyadic import gather
from .ops import chunks, rms, unit
from .pairs import _vjp1, columns, support
from .projection import project
from .transport import projected_neighbors, relative


def pair_inputs(o, b, j, cfg):
    """Sample outer products, input topology and relative tree phases."""
    n = b["layout"].n
    info = relative(o, b, o.ids(n)[:, None], j)
    m = b["modes"]
    blocks = []
    for sl in chunks(n, cfg.chunk):
        block = m[sl]
        other = m[j[sl]]
        gram = block.swapaxes(1, 2)[:, None] @ other
        blocks.append(o.ready(gram.reshape(len(block), j.shape[1], 16)))
    return o.cat((info, o.cat(blocks, 0)))


def embed(o, b, node, s, w, cfg):
    left = node @ w["left"]
    right = node @ w["right"]
    j = s.columns(o)
    x = pair_inputs(o, b, j, cfg)
    f = left[:, None] + columns(o, right, j, s, cfg.deterministic) + project(o, x, w["pair_input"])
    if s.layout.dense:
        return f
    p = s.layout.p
    # Reverse the relative orientation and transpose the sample product.
    tx = x[:, :p]
    gram = tx[..., 8:].reshape(len(node), p, 4, 4).swapaxes(-1, -2)
    tx = o.cat((tx[..., :4], -tx[..., 4:6], tx[..., 6:8], gram.reshape(len(node), p, 16)))
    rows = (
        right[:, None]
        + gather(o, left, s.piv, cfg.deterministic)[None]
        + project(o, tx, w["pair_input"])
    )
    return o.cat((f[:, :p], rows, f[:, p:] * o.float(s.valid)[..., None]), 1)


def candidates(o, b, pos, s, cfg):
    n = s.layout.n
    i = o.ids(n)[:, None]
    if s.layout.dense:
        return s.columns(o), s.mask(o)
    # Symmetric sequence jumps augment the geometric projections. They do
    # not impose a planarity constraint or depend on any target distance.
    jumps = o.constant([5, -5, 11, -11, 17, -17, 23, -23, 34, -34], o.index)
    near = projected_neighbors(o, pos)
    idx = o.cat((near, (i + jumps[None, :] + n * 4) % n))
    k = idx.shape[1]
    columns = o.ids(k)
    duplicate = (
        (idx[:, :, None] == idx[:, None, :]) & (columns[None, :] < columns[:, None])[None]
    ).any(-1)
    static = (idx[:, :, None] == b["static"][:, None, :]).any(-1)
    ok = (
        (idx != i)
        & (~static)
        & (~duplicate)
        & (b["position"][idx] < 0)
        & (b["position"][:, None] < 0)
    )
    return idx, ok


def score(o, b, node, h, pos, s, w, cfg, idx, detail=False):
    # Complex motif coordinates are stored as real/imaginary pairs. The real
    # Hermitian contraction is symmetric after exchange of the two projections.
    pooled = (
        o.collect(rms(o, h[sl]).mean(1) for sl in chunks(len(h), cfg.chunk))
        if o.lean
        else rms(o, h).mean(1)
    )
    code = o.cat((b["feats"], node, pooled))
    u = unit(o, code @ w["psi"])
    v = unit(o, code @ w["phi"])
    uv = o.cat((u, v))
    vu = o.cat((v, u))
    d = cfg.deterministic
    # A relative phase rotates the two components of each motif coordinate.
    i = o.ids(len(node))[:, None]
    rel = relative(o, b, i, idx)
    cs, sn = rel[..., 6], rel[..., 5]
    q = uv.reshape(len(u), -1, 2)
    k = columns(o, vu, idx, s, d).reshape(len(u), idx.shape[1], -1, 2)
    dot = (q[:, None] * k).sum(-1).sum(-1)
    area = (q[:, None, :, 0] * k[..., 1] - q[:, None, :, 1] * k[..., 0]).sum(-1)
    motif = 0.5 * (dot * cs + area * sn)
    diff = columns(o, pos, idx, s, d) - pos[:, None]
    scale = 8 if b["task"] == "R1" else 3
    sq = (diff * diff).sum(-1)
    response = 1 / (1 + sq / (scale * scale))
    spatial = response @ o.softmax(w["views"])
    x = o.stack((motif, spatial, rel[..., 2], rel[..., 3], rel[..., 1]))
    logits = x @ w["resonance"] - w["mu"][0]
    return (logits, sq) if detail else logits


def reciprocal(o, idx, ok, logits, count):
    """Positive logits, a degree cap and mutual selection. Padding is -1."""
    values = o.xp.where(ok, o.stop(logits), -1e9)
    rank = o.sortidx(-values)[:, :count]
    chosen = o.take(idx, rank)
    passed = o.take(values, rank) > 0
    accepted = passed & ((chosen[chosen] == o.ids(len(idx))[:, None, None]) & passed[chosen]).any(
        -1
    )
    return o.xp.where(accepted, chosen, -1), rank, accepted


def update(o, b, node, h, pos, s, w, cfg):
    idx, ok = candidates(o, b, pos, s, cfg)
    logits, sq = score(o, b, node, h, pos, s, w, cfg, idx, True)
    aux = dict(index=idx, allowed=ok, logits=logits, virtual_sq=sq)
    if not cfg.use_condensation:
        return h, s, aux
    chosen, rank, passed = reciprocal(o, idx, ok, logits, cfg.dynamic)
    sig = o.xp.sigmoid(logits)
    direction = w["condensed"]
    if s.layout.dense:
        # Keep the one-copy quotient. Activate existing slots in place.
        bit = (chosen[:, :, None] == o.ids(s.layout.n)[None, None, :]).any(1)
        return h + o.float(bit)[..., None] * sig[..., None] * direction, s, aux
    new = support(o, b, chosen, cfg.chunk)
    j = o.xp.where(passed, chosen, 0)
    features = pair_inputs(o, b, j, cfg)
    base = (node @ w["left"])[:, None] + gather(o, node @ w["right"], j, cfg.deterministic)

    # The rank rows have no repeats. The transpose is a bounded row map.
    def adjoint(g):
        match = rank[:, :, None] == o.ids(sig.shape[1])[None, None, :]
        return (o.float(match) * g[..., None]).sum(1)

    selected = _vjp1(o, sig, lambda x: o.take(x, rank), adjoint)
    incoming = base + features @ w["pair_input"] + selected[..., None] * direction
    z = o.cat((h[:, : -cfg.dynamic], incoming * o.float(passed)[..., None]), 1)
    return z, new, aux
