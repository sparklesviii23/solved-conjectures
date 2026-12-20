# (c) 2026 Vlad-Andrei Pomirleanu
"""Directional controls on independent vectors and nonsymmetric edge arrays."""

import numpy as np
from xi.connection import cayley, cross as vector_cross
from xi.trunk import rms
from omega.ops import rms as reference_rms


def compare(ops, grad, reference, fast, *args):
    o = ops
    trial = [o.array(x) for x in args]
    expected = reference(*trial)
    v = o.array(np.random.default_rng(42).standard_normal(expected.shape).astype("f"))

    def measure(fn):
        out = o.numpy(fn(*trial))
        _, gs = grad(lambda *x: (fn(*x) * v).sum(), *args)
        return [out, *gs]

    for a, b in zip(measure(reference), measure(fast), strict=True):
        assert np.isfinite(a).all() and np.isfinite(b).all()
        relative = float(np.max(abs(a - b)) / np.max(abs(a)))
        assert relative < 3.0e-6, relative


def test_volume_adjoint(ops, grad):
    o = ops
    rng = np.random.default_rng(300)
    z = rng.normal(size=(64, 2, 3, 4, 3)).astype("f")
    site = rng.normal(size=(64, 2)).astype("f")
    t = rng.uniform(size=(64, 2)).astype("f")
    u = o.array(t)

    def reference(v, target):
        a, b, c = [v[:, :, j] for j in range(3)]
        p, q, r = [vector_cross(o, x, y) for x, y in ((b, c), (c, a), (a, b))]
        h = o.xp.tanh((a * p).sum(-1) / 6.0)
        f = (h - target[..., None]) * (1.0 - h * h) * u[..., None] / 6.0
        return o.stack((p, q, r), 2) * f[:, :, None, :, None]

    def alternative(v, target):
        if o.device == "cuda":
            from xi.dense import Volume

            return Volume.apply(v, target, u)
        a, b, c = [v[:, :, j] for j in range(3)]
        p, q, r = [vector_cross(o, x, y) for x, y in ((b, c), (c, a), (a, b))]
        h = o.xp.tanh((b * q).sum(-1) / 6.0)
        f = (h - target[..., None]) * (1.0 - h * h) * u[..., None] / 6.0
        return o.stack((p, q, r), 2) * f[:, :, None, :, None]

    compare(o, grad, reference, alternative, z, site)


def test_radial_adjoint(ops, grad):
    o = ops
    rng = np.random.default_rng(955)
    x = rng.normal(size=(64, 4, 3)).astype("f")
    w = rng.uniform(size=(64, 64)).astype("f")
    d = rng.uniform(1.0, 10.0, size=(64, 64, 4)).astype("f")
    m = rng.uniform(0.0, 2.0, size=w.shape).astype("f")
    limit = o.array(0.5 * (m + m.T))

    def ref(x, w, d):
        q = x[:, None] - x[None]
        r = o.xp.sqrt((q * q).sum(-1) + 1.5)
        z = o.clip(limit[..., None] - r, 0.0, 1.0e6)
        c = (w[..., None] * (r - d) - z * z / (z + 0.5)) / r
        return (q * c[..., None]).sum(1)

    def fused(x, w, d):
        if o.device == "cuda":
            from xi.dense import Force

            return Force.apply(x, w, d, limit, 1.5, 0.5)
        y = x[:, None] - x[None]
        r = o.xp.sqrt((y * y).sum(-1) + 1.5)
        z = o.clip(limit[..., None] - r, 0.0, 1.0e6)
        return (y * (w[..., None] * (1.0 - d / r) - z * z / (r * (z + 0.5)))[..., None]).sum(1)

    compare(o, grad, ref, fused, x, w, d)


def test_rotational_adjoint(ops, grad):
    o = ops
    x = np.random.default_rng(33).normal(size=(127, 3)).astype("f")

    def ref(v):
        a, b, c = [v[:, j] for j in range(3)]
        skew = o.stack((a * 0, -c, b, c, b * 0, -a, -b, a, c * 0)).reshape(-1, 3, 3)
        p = (v * v).sum(-1)[:, None, None]
        return ((1.0 - p) * o.eye(3) + 2.0 * skew + 2.0 * v[:, :, None] * v[:, None, :]) / (1.0 + p)

    compare(o, grad, ref, lambda v: cayley(o, v), x)


def test_normalization_adjoint(ops, grad):
    o = ops
    for width in (16, 256):
        x = np.random.default_rng(width).normal(size=(257, width)).astype("f")
        compare(o, grad, lambda a: reference_rms(o, a), lambda a: rms(o, a), x)


def test_energy_adjoint(ops, grad):
    from xi.model import phase_energy

    o = ops
    rng = np.random.default_rng(42)
    for count in (1, 4):
        shape = (51, 32, 1)
        p = rng.uniform(0.01, 0.99, size=shape).astype("f")
        s = rng.uniform(3.0, 7.99, size=shape).astype("f")
        l = rng.uniform(1.0, 24.0, size=shape).astype("f")
        r = rng.uniform(0.1, 19.0, size=(51, 32, count)).astype("f")

        def direct(r, p, s, l):
            a = o.xp.sqrt(((r - s) / 0.9) ** 2 + 0.0225)
            b = o.xp.sqrt(((r - l) / 2.0) ** 2 + 0.0225)
            return -o.xp.log(p * o.xp.exp(0.15 - a) + (1.0 - p) * o.xp.exp(0.15 - b))

        compare(o, grad, direct, lambda *z: phase_energy(o, *z, 2.0), r, p, s, l)


def test_center_adjoint(ops, grad):
    from xi.connection import center

    o = ops
    x = np.random.default_rng(49).normal(size=(64, 4, 3)).astype("f")
    live = o.float(o.ids(64) < 48)

    def ref(x):
        u = live[:, None, None]
        return (x - (x * u).sum(0) / live.sum()) * u

    compare(o, grad, ref, lambda x: center(o, x, live), x)
