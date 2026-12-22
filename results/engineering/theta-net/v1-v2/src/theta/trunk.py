# (c) 2026 Vlad-Andrei Pomirleanu
"""Two directions of conditional pair dynamics and their metric readout."""

import math
import numpy as np
from .streaming import reversible
from omega.ops import rms
from omega.projection import project
from .multigrid import transpose
from .config import Config
from .sheaf import support, triangle, attention, sample_product, lift


def initialize(seed=0, cfg=Config()):
    rng = np.random.default_rng(seed)
    c, h = cfg.width, cfg.node
    ad = cfg.heads * cfg.head_dim
    size = 2 * c
    w = {}

    def add(key, a, b, scale=1.0):
        w[key] = (rng.normal(size=(a, b)) * (scale / math.sqrt(a))).astype("f")

    add("node", 48, h)
    add("residual", h, h, 0.65)
    add("ends", h, 2 * size, 0.52)
    add("input", 40, size, 0.85)
    add("inject", 4, size, 0.42)
    for t in range(2):
        add(f"attend{t}", size, 2 * cfg.triangle + 3 * ad, 0.6)
        add(f"context{t}", cfg.triangle + ad, c, 0.7)
        add(f"expand{t}", size, cfg.banks * size)
        add(f"reduce{t}", cfg.banks * size, size)
        add(f"gate{t}", size, cfg.banks, 0.45)
        add(f"mix{t}", size, c, 0.7)
    for t in range(cfg.depth):
        add(f"a{t}", c, c)
        w[f"b{t}"] = np.zeros(c, "f")
        add(f"w{t}", c, c * cfg.expansion)
        w[f"c{t}"] = np.zeros(c * cfg.expansion, "f")
    add("metric_in", size, size, 0.72)
    add("metric_out", size, 8, 0.35)
    add("shape_in", size + h, h, 0.8)
    add("shape_mid", h, h, 0.6)
    add("shape_out", h, 16, 0.35)
    return w


def count(w):
    return sum(math.prod(v.shape) for v in w.values())


def readout(o, h, valid):
    from omega.dyadic import exponent, encode, decode
    from omega.pairs import _vjp1

    live = valid[..., None]
    count = o.clip(o.cast(valid, o.i64).sum(1), 1, h.shape[1])[:, None]

    def mean(v):
        raw = o.xp.where(live, o.view(v, o.i32), 0)
        x = o.view(raw, o.fp)
        e = exponent(o, x)
        if o.device == "metal" and x.shape[1] <= 64:
            from omega.metal_grid import star

            acc = star(x, e, 30)
        else:
            acc = encode(o, x, e, 30).sum(1)
        # Round the quotient on the common grid, with ties to an even integer.
        mag = o.xp.abs(acc)
        whole = mag // count
        rest = 2 * (mag - whole * count)
        up = (rest > count) | ((rest == count) & ((whole & 1) != 0))
        result = whole + o.cast(up, o.i64)
        return decode(o, o.xp.where(acc < 0, -result, result), e, 30)

    def adjoint(g):
        return o.xp.where(live, (g / o.float(count))[:, None], 0.0)

    return _vjp1(o, h, mean, adjoint)


def modulate(o, pool, w, t, cfg, packed=False):
    """Mixture of width-64 maps of a masked pair row."""
    z = rms(o, pool)
    gate = o.softmax(project(o, z, w[f"gate{t}"]), -1)
    local = o.xp.tanh(project(o, z, w[f"expand{t}"])).reshape(len(z), cfg.banks, -1)
    channels = (local * gate[..., None]).reshape(len(z), -1)
    if packed:
        from .streaming import bank_reduce
        return math.sqrt(cfg.banks) * bank_reduce(o, channels, w[f"reduce{t}"])
    return math.sqrt(cfg.banks) * project(o, channels, w[f"reduce{t}"])


def entry(o, b, s, w, cfg):
    node = o.xp.tanh(project(o, b["node"], w["node"]))
    node = rms(o, node + o.xp.tanh(project(o, node, w["residual"])))
    left, right = lift(o, project(o, node, w["ends"]), s)
    data = o.cat((b["edge"], sample_product(o, b["modes"], s)))
    z = project(o, data, w["input"]) + left[..., : 2 * cfg.width] + right[..., 2 * cfg.width :]
    return o.xp.tanh(z) * o.float(b["valid"])[..., None], node


def stage(o, h, b, s, w, t, cfg):
    valid = b["valid"]
    mask = o.float(valid)[..., None]
    if t:
        h = h + project(o, b["inject"], w["inject"]) * mask
        h = transpose(o, h, s)
    bank = modulate(o, readout(o, h, valid), w, t, cfg)
    if o.device == "metal":
        from .metal_v2 import normalize
        z = normalize(h, bank, valid)
    else:
        z = rms(o, h)
        z = (z + 0.38 * bank[:, None] + 0.12 * bank[:, None] * z) * mask
    q = project(o, z, w[f"attend{t}"])
    if b["task"]=="D":
        if cfg.stress_radius:
            q=q*o.xp.rsqrt(1.+(q*q).mean(-1,keepdims=True)/(cfg.stress_radius**2))
        if cfg.stress_gain!=1.:
            q=q*cfg.stress_gain
    d = cfg.triangle
    a = o.xp.tanh(q[..., :d])
    bval = o.xp.tanh(q[..., d : 2 * d])

    def fuse(z):
        return z.reshape(*z.shape[:2], 4, 4).mean(-1)

    product = triangle(o, fuse(a), fuse(bval), s, cfg)
    eff = o.clip(mask.sum(1, keepdims=True), 1.0, 1.0e6)
    # Above the quotient threshold each triangle represents a full inner
    # dimension of n, including the implicit low-rank contraction.
    normalizer = eff if s.layout.n <= 512 else eff * 0.0 + float(s.layout.n)
    scaled = o.xp.tanh(product * o.xp.rsqrt(normalizer))
    scaled = o.cat(
        (scaled, scaled * scaled, o.xp.tanh(2.0 * scaled), scaled * (1.0 - scaled * scaled))
    )
    attended = attention(o, q[..., 2 * d :], valid, cfg)
    mixed = project(o, o.cat((scaled, attended)), w[f"context{t}"])
    drive = o.xp.tanh(project(o, z, w[f"mix{t}"]) + mixed) * mask
    layers = range(t * cfg.depth // 2, (t + 1) * cfg.depth // 2)
    params = tuple(w[f"{key}{j}"] for j in layers for key in ("a", "b", "w", "c"))
    y = reversible(o, h, drive, params, cfg) * mask
    return transpose(o, y, s) if t else y


def heads(o, node, h, b, s, w):
    summary = readout(o, h, b["valid"])
    q = project(o, o.cat((node, summary)), w["shape_in"])
    state = o.xp.tanh(q)
    site = project(o, state + o.xp.tanh(project(o, state, w["shape_mid"])), w["shape_out"])
    z = project(o, rms(o, h), w["metric_in"])
    raw = project(o, o.xp.tanh(z), w["metric_out"])
    raw = 0.5 * (raw + transpose(o, raw, s)) * o.float(b["valid"])[..., None]
    return site, raw


def trunk(o, w, b, cfg=Config()):
    s = support(o, b)

    if s.layout.folded:
        from .streaming import packed_trunk

        return packed_trunk(o, w, b, s, cfg)
    h, node = entry(o, b, s, w, cfg)
    for t in range(2):
        h = stage(o, h, b, s, w, t, cfg)
    site, raw = heads(o, node, h, b, s, w)
    return s, site, raw
