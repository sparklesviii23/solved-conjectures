# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
import pytest
from xi.algebra import topology, Jet, triangle, edge, transpose
from gate import dense, witness
from xi.capacity import scale, packets, marginal


def check(a, b, tol=1e-6):
    assert np.isfinite(a).all() and np.isfinite(b).all()
    error = float(np.max(np.abs(a - b)))
    assert error < tol, error


def test_capacity(ops):
    o = ops
    u, p, q = [o.array(x.astype("f")) for x in witness()]
    for cap, ref in zip((False, True), dense()):
        x, y = scale(o, u, *packets(o, u, p, q), cap=cap)
        z = o.numpy(x @ y.T)
        check((z + z.T) * 0.5, ref)
        check(o.numpy(marginal(o, x, y)), ref.sum(1))
        assert bool(o.numpy(marginal(o, x, y)).max() <= 0.500001) == cap


@pytest.mark.parametrize("n,k", [(20, 20), (32, 32), (48, 48), (73, 32)])
def test_rescue(ops, n, k):
    o = ops
    rng = np.random.default_rng(n)
    f = lambda *s: o.array(rng.normal(size=s).astype("f") * 0.12)
    i = np.arange(n)[:, None]
    j = (
        np.broadcast_to(np.arange(n), (n, n)).copy()
        if k == n
        else (i + np.r_[1 : k // 2 + 1, -k // 2 : 0]) % n
    )
    s = topology(o, o.array(j, o.index), o.array(j >= 0))

    def sample():
        z = Jet(f(n, 2, 16), f(n, 2, 16), f(n, k, 2))
        x = o.numpy(z.l).transpose(1, 0, 2) @ o.numpy(z.r).transpose(1, 2, 0)
        x[:, i, j] += o.numpy(z.residual).transpose(2, 0, 1)
        return z, x

    a, x = sample()
    b, y = sample()
    t = a.apply(o, s, o.xp.tanh, f(n, 2, 16), f(n, 2, 16))
    check(o.numpy(t.value(o, s)), np.tanh(x[:, i, j].transpose(1, 2, 0)))
    for incoming in (False, True):
        z = triangle(o, s, a, b, f(32, 16), f(32, 16), incoming)
        full = x.transpose(0, 2, 1) @ y if incoming else x @ y.transpose(0, 2, 1)
        check(o.numpy(edge(o, z.l, z.r, s) + z.residual), full[:, i, j].transpose(1, 2, 0))


@pytest.mark.parametrize("n", [20, 32, 48])
def test_duality(ops, grad, n):
    o = ops
    rng = np.random.default_rng(411 + n)
    sample = lambda *shape: rng.normal(size=shape).astype("f") * 0.09
    pars = [sample(n, 2, 16), sample(n, 2, 16), sample(n, n, 2)] * 2 + [
        sample(32, 16),
        sample(32, 16),
    ]
    idx = o.array(np.tile(np.arange(n), (n, 1)), o.index)
    mask = idx >= 0
    results = []
    for dense_path in (True, False):
        s = topology(o, idx, mask, dense_path)

        def run(*p):
            a = Jet(*p[:3])
            b = Jet(*p[3:6])
            product = triangle(o, s, a, b, *p[6:])
            return product.value(o, s) + 0.01 * edge(o, product.l, product.r, s)

        z = run(*(o.array(x) for x in pars))
        results.append([o.numpy(z), *grad(lambda *p: (run(*p) ** 2).mean(), *pars)[1]])
    for a, b in zip(*results):
        check(a, b)
