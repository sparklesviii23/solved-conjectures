# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np

from omega.conformal import infinity, lift, product, simplex, vector
from omega.geometry import orient, volume


def test_generators(ops, rng):
    o = ops
    e = vector(o, o.eye(5))
    product_ab = product(o, e[:, None], e[None, :])
    anti = o.numpy(product_ab + product_ab.swapaxes(0, 1))
    np.testing.assert_array_equal(anti[..., 0], 2 * np.diag([1, 1, 1, 1, -1]))
    np.testing.assert_array_equal(anti[..., 1:], 0)
    a, b, c = (o.array(rng.normal(size=32).astype("f")) for _ in range(3))
    lhs = product(o, product(o, a, b), c)
    rhs = product(o, a, product(o, b, c))
    np.testing.assert_allclose(o.numpy(lhs), o.numpy(rhs), rtol=3e-5, atol=2e-5)


def test_null_pair_metric(ops, rng):
    o = ops
    x = rng.normal(size=(8, 3)).astype("f")
    p = lift(o, o.array(x))
    dot = product(o, p[:, None], p[None, :])[..., 0]
    np.testing.assert_allclose(
        o.numpy(dot), -0.5 * ((x[:, None] - x[None]) ** 2).sum(-1), atol=3e-6
    )
    np.testing.assert_allclose(o.numpy(product(o, p, infinity(o))[..., 0]), -1, atol=1e-6)


def test_blade_volume_and_mirror(ops, rng):
    o = ops
    n = 21
    stars = (np.arange(n)[:, None] + np.arange(1, 4)) % n
    idx = o.array(stars, o.index)
    x = o.array(rng.normal(size=(n, 3)).astype("f"))
    blade = o.numpy(simplex(o, x, idx))
    local = o.numpy(volume(o, x, idx))
    np.testing.assert_allclose(blade, local, rtol=5e-6, atol=3e-6)
    np.testing.assert_allclose(o.numpy(simplex(o, -x, idx)), -blade, atol=3e-6)
    z = o.zeros((n,))
    valid = o.ids(n) >= 0
    np.testing.assert_array_equal(o.numpy(orient(o, x, idx, z, valid, 1.0)), o.numpy(x))
    np.testing.assert_array_equal(o.numpy(orient(o, -x, idx, z, valid, 1.0)), o.numpy(-x))
