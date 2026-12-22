# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
import pytest

from omega.geometry import _qr3
from omega.linalg import small_spd
from omega.ops import norm


@pytest.mark.parametrize("n", [20, 48, 128, 256])
def test_basis_derivative(ops, rng, grad, n):
    o = ops
    x = rng.normal(size=(n, 3)).astype("f")
    seed = rng.normal(size=(n, 3)).astype("f")
    dx = rng.normal(size=(n, 3))

    def evaluate(a):
        u, r = np.linalg.qr(a.astype(float), mode="reduced")
        return (u * np.sign(np.diag(r)) * seed).sum()

    def f(a):
        return (_qr3(o, a) * o.array(seed)).sum()

    value, (g,) = grad(f, x)
    h = 1e-4
    np.testing.assert_allclose(value, evaluate(x), atol=5e-6)
    ref = (evaluate(x + h * dx) - evaluate(x - h * dx)) / (2 * h)
    np.testing.assert_allclose((g * dx).sum(), ref, rtol=2e-5, atol=5e-6)


def test_inverse_core_adjoint(ops, rng, grad):
    o = ops
    x = rng.normal(size=(3, 3)).astype("f")
    a = np.eye(3, dtype="f") + 0.1 * x @ x.T
    seed = rng.normal(size=(3, 3)).astype("f")
    _, (g,) = grad(lambda u: (small_spd(o, u) * o.array(seed)).sum(), a)
    b = np.linalg.inv(a.astype(float))
    np.testing.assert_allclose(o.numpy(small_spd(o, o.array(a))), b, atol=1e-6)
    np.testing.assert_allclose(g, -b.T @ seed @ b.T, atol=2e-6)


@pytest.mark.parametrize("n", [20, 48, 80])
def test_directed_radial_adjoint(ops, rng, grad, n):
    o = ops
    x = rng.normal(size=(n, 3)).astype("f")
    w = rng.uniform(size=(n, n)).astype("f")
    d = rng.uniform(0.25, 4, size=(n, n)).astype("f")
    b = rng.uniform(0.5, 2, size=(n, n)).astype("f")
    seed = rng.normal(size=(n, 3)).astype("f")
    eps2 = 0.36

    def f(q, h, r):
        cutoff = o.array(b)
        if o.device == "cuda":
            from omega.cuda_dense import Radial

            y = Radial.apply(q, h, r, cutoff, eps2)
        else:
            diff = q[:, None] - q[None]
            length = norm(o, diff, eps2)
            c = h * (length - r) - 1.75 * o.clip(cutoff - length, 0.0, 1e6)
            y = ((c / length)[..., None] * diff).sum(1)
        return (y * o.array(seed)).sum()

    value, derivatives = grad(f, x, w, d)

    def reference(q, h, r):
        z = q[:, None] - q[None]
        length = np.sqrt(np.sum(z * z, axis=-1) + eps2)
        c = h * (length - r) - 1.75 * np.maximum(b - length, 0.0)
        return ((c / length)[..., None] * z * seed[:, None]).sum()

    base = [t.astype(float) for t in (x, w, d)]
    np.testing.assert_allclose(value, reference(*base), rtol=1e-5, atol=2e-4)
    for k, g in enumerate(derivatives):
        v = rng.normal(size=g.shape)

        def shifted(h, k=k, v=v):
            p = base.copy()
            p[k] = p[k] + h * v
            return reference(*p)

        h = 1e-6
        expected = (shifted(h) - shifted(-h)) / (2 * h)
        np.testing.assert_allclose((g * v).sum(), expected, rtol=2e-5, atol=2e-4)
