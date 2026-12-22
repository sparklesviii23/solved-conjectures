# (c) 2026 Vlad-Andrei Pomirleanu
import math

import numpy as np
import pytest

from omega.config import Config
from omega.data import fixture, prepare
from omega.dyadic import (
    exact_sum,
    exponent,
    gather,
    reduce_sum,
    segment_sum,
)
from omega.linalg import Woodbury, ridge_inverse, tridiagonal
from omega.pairs import factors, neighbors, sparse_product, support, transpose, triangle


def test_all_layouts():
    cfg = Config()
    for n in range(4, 65537):
        spec = cfg.layout(n)
        assert spec.slots <= min(n, 80)
        assert spec.dense == (n <= 80)
        if spec.dense:
            assert spec.p == n and spec.k == 0
        else:
            assert spec.p == min(n // 4, 24) and spec.k == min(n - 2 * spec.p, 32)
    assert cfg.layout(20).slots * 20 == 400


def test_dyadic_counterexample(ops):
    o = ops
    x = o.array([1e20, 1.0, -1e20])
    assert o.numpy(reduce_sum(o, x)) == 0
    assert o.numpy(exact_sum(o, x)) == 1
    assert o.numpy(exponent(o, o.zeros((20,)))) == 0
    assert o.numpy(exponent(o, o.array([0.25]))) == -1


def test_range_and_ties(ops, rng):
    o = ops
    raw = rng.integers(0, 0x7F000000, size=(83, 128), dtype=np.int32)
    x = raw.view(np.float32) * rng.choice([-1.0, 1.0], size=raw.shape).astype("f")
    x[:, :5] = 0
    x[:3, 0] = [1, 2**-24, 0]
    x[:3, 1] = [1, 2**-24, 2**-24]
    x[:3, 2] = [1, 2**-24, 2**-45]
    x[:3, 3] = [1e32, -1e32, -1.0]
    x[:2, 4] = np.array([1, 1], np.uint32).view("f")
    expected = np.array([math.fsum(t) for t in x.T], dtype="f")
    for data in (x, x[rng.permutation(len(x))]):
        result = o.numpy(exact_sum(o, o.array(data)))
        np.testing.assert_array_equal(result.view("u4"), expected.view("u4"))


def test_segment_inverse_and_gather(ops, grad, rng):
    o = ops
    index = rng.integers(0, 19, size=(21, 8), dtype="i")
    x = rng.normal(size=(21, 8, 7)).astype("f")
    a = np.zeros((23, 7), dtype="d")
    np.add.at(a, index, x)
    v = o.array(index, o.index)
    sums = o.numpy(segment_sum(o, o.array(x), v, len(a)))
    np.testing.assert_allclose(sums, a, atol=2e-6)
    _, (g,) = grad(lambda z: (gather(o, z, v) * o.array(x)).sum(), a.astype("f"))
    np.testing.assert_array_equal(g, sums)


@pytest.mark.parametrize("p", [3, 8, 24])
def test_householder_condition_and_value(ops, p, rng):
    o = ops
    q, _ = np.linalg.qr(rng.normal(size=(p, p)))
    u, _ = np.linalg.qr(rng.normal(size=(p, p)))
    m = (q @ np.diag(np.geomspace(1, 1e-6, p)) @ u.T).astype("f")
    m64 = m.astype(float)
    eps = 0.001
    aug = np.vstack([m64, np.sqrt(eps) * np.eye(p)])
    expected = np.linalg.lstsq(aug, np.eye(2 * p, p), rcond=None)[0]
    np.testing.assert_allclose(np.linalg.cond(aug) ** 2, np.linalg.cond(aug.T @ aug), rtol=1e-10)
    for ref in [True, False]:
        got = o.numpy(ridge_inverse(o, o.array(m), eps, ref))
        assert np.isfinite(got).all()
        assert np.linalg.norm(got - expected) / np.linalg.norm(expected) < 1e-5


def test_householder_directional_derivative(ops, rng, grad):
    o = ops
    m = rng.normal(size=(5, 5)).astype("f")
    v = rng.normal(size=(5, 5)).astype("f")

    def f(x):
        return (ridge_inverse(o, x, 0.1, True) ** 2).sum()

    _, (g,) = grad(f, m)

    def loss(x):
        a = np.vstack([x, np.sqrt(0.1) * np.eye(5)])
        return np.sum(np.linalg.lstsq(a, np.eye(10, 5), rcond=None)[0] ** 2)

    m = m.astype("d")
    ref = (loss(m + 1e-5 * v) - loss(m - 1e-5 * v)) / 2e-5
    np.testing.assert_allclose((g * v).sum(), ref, rtol=2e-4, atol=2e-5)


@pytest.mark.parametrize("n", [1, 2, 7, 24, 128])
def test_woodbury(ops, rng, n):
    o = ops
    diag = rng.uniform(3.0, 4.0, n).astype("f")
    off = -rng.uniform(0.0, 1.0, n - 1).astype("f")
    t = np.diag(diag) + np.diag(off, 1) + np.diag(off, -1)
    u = rng.normal(size=(n, 4)).astype("f") / math.sqrt(n)
    wt = rng.uniform(0.25, 2.0, 4).astype("f")
    x = rng.normal(size=(n, 3)).astype("f")
    got = o.numpy(tridiagonal(o, o.array(diag), o.array(off), o.array(x)))
    np.testing.assert_allclose(got, np.linalg.solve(t, x), atol=1e-6)
    for exact in (False, True):
        solve = Woodbury(o, *map(o.array, [diag, off, u, wt]), exact)
        got = o.numpy(solve(o.array(x)))
        np.testing.assert_allclose(got, np.linalg.solve(t + (u * wt) @ u.T, x), atol=5e-6)


def _small(ops):
    cfg = Config.small()
    b = ops.convert(prepare(fixture(29), "A", cfg))
    return cfg, support(ops, b)


def test_involution(ops, rng, grad):
    o = ops
    cfg, s = _small(o)
    tau = o.numpy(s.reverse)
    assert np.array_equal(tau[tau], np.arange(len(tau)))
    a = rng.normal(size=(29, s.layout.slots, 3)).astype("f")
    b = o.numpy(transpose(o, transpose(o, o.array(a), s), s))
    np.testing.assert_array_equal(a, b)
    _, (g,) = grad(lambda x: neighbors(o, x, s).sum(), np.ones((29, 1), "f"))
    np.testing.assert_array_equal(g[:, 0], o.numpy(s.valid).sum(1))


def test_sparse_product_adjoint(ops, rng, grad):
    o = ops
    cfg, s = _small(o)
    n, k = 29, s.layout.k
    a, b, w = rng.normal(size=(3, n, k, 3)).astype("f")
    ok = o.numpy(s.valid)
    idx = np.where(ok)[0], o.numpy(s.nbr)[ok]

    def dense(x):
        v = np.zeros((n, n, 3))
        v[idx] = x[ok]
        return v.transpose(2, 0, 1)

    def read(x):
        v = np.zeros_like(a)
        v[ok] = x.transpose(1, 2, 0)[idx]
        return v

    x, y, z = map(dense, [a, b, w])
    f = lambda i, j: (sparse_product(o, i, j, s, 5) * o.array(w)).sum()
    value, (da, db) = grad(f, a, b)
    np.testing.assert_allclose(value, ((x @ y.swapaxes(1, 2)) * z).sum(), atol=1e-5)
    np.testing.assert_allclose(da, read(z @ y), atol=1e-6)
    np.testing.assert_allclose(db, read(z.swapaxes(1, 2) @ x), atol=1e-6)


def test_dense_quotient(ops, rng, monkeypatch):
    o = ops
    cfg = Config()
    b = o.convert(prepare(fixture(20), "A", cfg))
    s = support(o, b)
    a, c = rng.normal(size=(2, 20, 20, 4)).astype("f")

    def fail(*args):
        raise AssertionError("Dense quotient called the inverse")

    monkeypatch.setattr("omega.pairs.cross_inverse", fail)
    result = triangle(o, o.array(a), o.array(c), s, cfg)
    expected = np.einsum("ikc,jkc->ijc", a, c)
    np.testing.assert_allclose(o.numpy(result), expected, atol=6e-6)


def test_sparse_full_product(ops, rng):
    o = ops
    cfg, s = _small(o)
    a, b = rng.normal(size=(2, 29, s.layout.slots, 2)).astype("f")
    idx = np.where(o.numpy(s.valid))[0], o.numpy(s.nbr)[o.numpy(s.valid)]
    p = o.numpy(s.piv)

    def expand(v):
        u, w, r = map(o.numpy, factors(o, o.array(v), s, cfg))
        z = np.einsum("ick,jck->ijc", u, w)
        z[idx] += r[o.numpy(s.valid)]
        return z

    out = np.einsum("ikc,jkc->ijc", expand(a), expand(b))
    result = o.numpy(triangle(o, o.array(a), o.array(b), s, cfg))
    np.testing.assert_allclose(result[:, : len(p)], out[:, p], rtol=2e-4, atol=3e-4)
    np.testing.assert_allclose(
        result[:, len(p) : 2 * len(p)], out[p].swapaxes(0, 1), rtol=2e-4, atol=3e-4
    )
    np.testing.assert_allclose(
        result[:, 2 * len(p) :][o.numpy(s.valid)], out[idx], rtol=2e-4, atol=3e-4
    )


def test_varying_ridge_adjoint(ops, rng, grad):
    o = ops
    p = 12
    m = rng.normal(size=(2, p, p)).astype("f")
    seed = rng.normal(size=m.shape)
    d = rng.normal(size=m.shape)
    eps = np.array([0.1, 0.4], "f")
    delta = np.array([0.1, -0.15], "d")

    def f(x, e):
        return (ridge_inverse(o, x, e) * o.array(seed.astype("f"))).sum()

    _, (dx, de) = grad(f, m, eps)

    def loss(a, b):
        result = 0.0
        for mi, ei, g in zip(a, b, seed, strict=True):
            block = np.vstack([mi, np.sqrt(ei) * np.eye(p)])
            result += (np.linalg.lstsq(block, np.eye(2 * p, p), rcond=None)[0] * g).sum()
        return result

    h = 1e-5
    ref = (loss(m + h * d, eps + h * delta) - loss(m - h * d, eps - h * delta)) / (2 * h)
    np.testing.assert_allclose((dx * d).sum() + (de * delta).sum(), ref, rtol=3e-5, atol=2e-5)
