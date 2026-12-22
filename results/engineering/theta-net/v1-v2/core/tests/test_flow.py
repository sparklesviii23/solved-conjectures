# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
import pytest

from omega.config import Config
from omega.data import fixture, prepare
from omega.dyadic import pack
from omega.flow import drift, force, forward_int, inverse_int, reversible, taped
from omega.model import count, forward, initialize
from omega.objective import loss


def example(rng, depth):
    cfg = Config.small(depth=depth)
    a = lambda *s: rng.normal(size=s).astype("f") * 0.3
    x = [a(6, 7, 16), a(6, 7, 8)]
    for _ in range(depth):
        x.extend((a(8, 8), a(8), a(8, 16), a(16)))
    return cfg, x


@pytest.mark.parametrize("depth", [2, 9, 24])
def test_bit_recovery(ops, rng, depth):
    o = ops
    cfg, x = example(rng, depth)
    z, d, *par = [o.array(t) for t in x]
    state = forward_int(o, z, d, par, cfg)
    recovered = inverse_int(o, state, d, par, cfg)
    for i, half in enumerate((z[..., :8], z[..., 8:])):
        orig, e = pack(o, half, cfg.bits)
        np.testing.assert_array_equal(o.numpy(orig), o.numpy(recovered[i]))
        np.testing.assert_array_equal(o.numpy(e), o.numpy(recovered[2 + i]))


def test_reconstruction_adjoint(ops, rng, grad):
    o = ops
    cfg, vs = example(rng, 6)

    def run(method):
        return grad(lambda x, d, *par: (method(o, x, d, par, cfg) ** 2).mean(), *vs)

    a, g = run(reversible)
    b, h = run(taped)
    np.testing.assert_equal(a, b)
    for u, v in zip(g, h):
        np.testing.assert_allclose(u, v, rtol=1e-6, atol=1e-8)


def test_symplectic_continuous_control(ops, rng, grad):
    o = ops
    cfg, vs = example(rng, 2)
    d = o.array(vs[1][0, 0])
    a, b, w, c = [o.array(y) for y in vs[2:6]]

    def step(x):
        p = x[8:] + force(o, x[:8], d, a, b)
        return o.cat((x[:8] + drift(o, p, w, c, cfg), p))

    x = vs[0][0, 0]
    jac = np.stack([grad(lambda u, i=i: step(u)[i], x)[1][0] for i in range(16)])
    zero = np.zeros((8, 8))
    j = np.block([[zero, np.eye(8)], [-np.eye(8), zero]])
    np.testing.assert_allclose(jac.T @ j @ jac, j, atol=2e-6)


def test_constant_saved_state(ops, rng):
    if not ops.is_torch:
        # The MLX transform exposes its retained integer outputs directly.
        for n in (2, 12):
            cfg, vs = example(rng, n)
            x, d, *p = map(ops.array, vs)
            state = forward_int(ops, x, d, p, cfg)
            assert sum(v.size for v in state) == x.size + 2
        return
    sizes = []
    for depth in (2, 12):
        cfg, vs = example(rng, depth)
        x, d, *p = [ops.array(v).requires_grad_(True) for v in vs]
        params = {v.data_ptr() for v in p}
        kept = []

        def save(t, params=params, kept=kept):
            if t.data_ptr() not in params:
                kept.append(t.numel() * t.element_size())
            return t

        with ops.xp.autograd.graph.saved_tensors_hooks(save, lambda z: z):
            reversible(ops, x, d, p, cfg)
        sizes.append(sum(kept))
    assert sizes[0] > 0 and sizes[0] == sizes[1]


@pytest.mark.parametrize("task,n", [("R1", 12), ("R2", 15), ("A", 27), ("D", 24)])
def test_end_to_end(ops, rng, grad, task, n):
    o = ops
    cfg = Config.small()
    params = initialize(cfg, 3)
    b = o.convert(prepare(fixture(n, seed=2, task=task), task, cfg))
    y = o.array(rng.normal(size=(n, 10 if task == "D" else 3)).astype("f"))

    def f(*p):
        out = forward(o, dict(zip(params, p)), b, cfg)
        return loss(o, b, out, y, cfg)

    value, g = grad(f, *params.values())
    assert value > 0
    assert len(g) == len(params)
    assert all(np.isfinite(v).all() for v in g)
    assert np.max(abs(g[0])) > 0


def test_model_size_and_finite_guard(ops):
    assert 735000 <= count(initialize()) <= 765000
    for v in (np.nan, np.inf, -np.inf):
        with pytest.raises(FloatingPointError):
            ops.finite({"value": [ops.array([v])]})
