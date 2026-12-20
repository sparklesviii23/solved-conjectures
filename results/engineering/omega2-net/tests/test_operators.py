# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
from omega2.operators import (
    energy,
    collapse,
    packets,
    scale,
    marginal,
    volume,
    four_targets,
    wells,
    support,
    pivots,
)


def test_padding(ops, grad, rng):
    o = ops
    n = 45
    x = rng.normal(size=(n, 17)).astype("f")

    def fn(y):
        u = o.xp.sigmoid(y[:, 0]) * o.float(o.ids(len(y)) < n)
        a, b = packets(o, u, o.xp.sigmoid(y[:, 1:9]), o.xp.sigmoid(y[:, 9:]))
        m = marginal(o, *scale(o, u, a, b, cap=True))
        return (m * m).sum() / n

    f, g = grad(fn, x)
    v, h = grad(fn, np.pad(x, ((0, 19), (0, 0))))
    assert abs(f - v) < 1e-6 and np.max(abs(g[0] - h[0][:n])) < 1e-6
    assert not h[0][n:].any() and np.any(g[0])


def test_quartet(ops):
    o = ops
    x = o.array(np.array([[0, 0, 0], [1, 0, 0], [0, 0, 1], [0, 1, 0]], "f"))
    for sign in (-1, 1):
        assert o.numpy(volume(o, x * sign, o.ids(1), o.ids(1) + 3))[0] == sign


def test_modes(ops):
    o = ops
    raw = o.array(np.zeros((4, 3), "f"))
    p, s, l = wells(o, raw, -0.4)
    d = four_targets(
        o,
        p,
        s,
        l,
        np.array([[0, 14], [1, 14], [2, 15], [3, 16]]),
        o.array(np.array([4, 3, 2, 1], "f")),
        0.25,
    )
    assert np.array_equal((o.numpy(d) == 5.5).sum(1), np.arange(4))
    assert np.isfinite(o.numpy(energy(o, d, p, s, l, 1.0, 1.0))).all()


def test_hinge(ops):
    o = ops
    # A short state with probability below one half can overcome the open prior
    # with a sufficiently strong independent constraint.
    d = o.array(np.array([13, 5, 5, 5], "f"))
    p = d * 0 + 0.4
    e = energy(o, d, p, 5, 13, 0.4, 0.4)
    assert np.argmin(o.numpy(e)) == 0
    x = d[:, None, None]
    for target in [5, 13]:
        score = e + 0.1 * (d - target) ** 2
        assert o.numpy(collapse(o, x, score, False, 1.0)).item() == target
        assert abs(o.numpy(collapse(o, x, score, True, 0.1)).item() - target) < 1e-5


def test_support(ops, rng):
    for n in (16, 45, 56, 57, 79, 80, 81, 161):
        x = rng.standard_normal((n, 32)).astype("f")
        p = pivots(ops, ops.array(x), n)
        s = support(n, p, [(i, i + 1) for i in range(n - 1)])
        assert all(i + 1 in s[i] and i in s[i + 1] for i in range(n - 1))
        if n <= 56:
            assert (np.sort(s, axis=1) == np.arange(n)).all()
