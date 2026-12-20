# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
import pytest
from sigma.config import Config
from sigma.model import initialize, count
from sigma.sheaf import support, sample_product, contractions, attention, triangle
from sigma.observations import preprocess
from omega.pairs import reverse_edges
from omega.runtime import info
from scaledata import make


def test_shape_and_count():
    cfg = Config()
    assert cfg.node <= 96 and cfg.width == 32 and cfg.triangle == 16
    assert 740000 <= count(initialize()) <= 765000
    bank = sum(
        v.size for k, v in initialize().items() if k.startswith(("expand", "gate", "reduce"))
    )
    assert bank > 0.8 * count(initialize()) and cfg.reference_qr


def test_engine(device):
    import os
    from omega import guards

    name = os.environ.get("SIGMA_BACKEND", "cpu")
    assert guards._installed and guards.LIMIT == 10500000000 and guards.CACHE == 2000000000
    assert device.is_torch == (name == "cpu")
    if name == "metal":
        assert info(device)["device"] == "Apple M4 Pro"


@pytest.mark.parametrize("n", [64, 80, 81, 128, 256])
def test_incidence_and_samples(device, n):
    o = device
    e = make(n)
    b = preprocess(o, e)
    s = support(o, b)
    if n <= 80:
        i, j = np.broadcast_arrays(np.arange(n)[:, None], np.arange(n)[None, :])
    else:
        rev = o.numpy(s.reverse)
        assert np.array_equal(rev[rev], np.arange(len(rev)))
        nbr, live, common = [o.numpy(v) for v in (s.nbr, s.valid, s.tri)]
        k = s.layout.k
        inverse = np.full((n, n), k)
        row, col = np.where(live)
        inverse[row, nbr[live]] = col
        cross = inverse[nbr[:, :, None], nbr[:, None, :]]
        assert np.array_equal(common, np.where(live[:, :, None] & live[:, None, :], cross, k))
        x = np.random.default_rng(n).integers(0, 2**31, (n, k, 9), dtype=np.int32).view("f")
        v = o.array(x)
        assert o.numpy(reverse_edges(o, reverse_edges(o, v, s), s)).tobytes() == x.tobytes()
        piv = o.numpy(s.piv)
        horiz, vert = np.broadcast_arrays(piv[None, :], np.arange(n)[:, None])
        i = np.column_stack((vert, horiz, np.broadcast_to(np.arange(n)[:, None], nbr.shape)))
        j = np.column_stack((horiz, vert, nbr))
    m = e["M"].transpose(1, 0, 2).astype(float) / 8
    ref = (m[i].swapaxes(-2, -1) @ m[j]).reshape(n, i.shape[1], 16)
    est = o.numpy(sample_product(o, b["modes"], s))
    assert np.max(abs(ref - est)) < 3.0e-6


def test_diagonal_mask(device):
    o = device
    rng = np.random.default_rng(942)
    valid = np.ones((11, 11), bool) ^ np.eye(11, dtype=bool)
    z = rng.normal(size=(11, 11, 48)).astype("f")
    base = o.numpy(attention(o, o.array(z), o.array(valid), Config())).copy()
    z[~valid] = 50.0
    again = o.numpy(attention(o, o.array(z), o.array(valid), Config()))
    assert np.array_equal(base, again)
    assert np.all(base[~valid] == 0)


def test_sparse_adjoint(device):
    o = device
    s = support(o, preprocess(o, make(87)))
    cfg = Config()
    dot, times, common = contractions(o, s, cfg)
    n, k = s.nbr.shape
    rng = np.random.default_rng(37)
    a, b, u, v = [
        rng.standard_normal(shape).astype("f")
        for shape in ((n, k, 4), (n, k, 4), (n, 4, 8), (n, 4, 8))
    ]
    mask = o.numpy(s.valid)
    a[~mask] = 0
    b[~mask] = 0

    def objective(a, b, u, v):
        x = dot(u, v) * 0.053 + common(a, b) * 0.16
        y = times(a, v) * 0.07
        return (x * x).sum() + (y * y).sum()

    weights = [o.array(t) for t in (a, b, u, v)]
    if o.is_torch:
        for t in weights:
            t.requires_grad_(True)
        val = objective(*weights)
        g = o.xp.autograd.grad(val, weights)
    else:
        val, g = o.xp.value_and_grad(objective, argnums=(0, 1, 2, 3))(*weights)
    nbr = o.numpy(s.nbr)
    i, j = np.where(mask)

    def direct(a, b, u, v):
        A = np.zeros((n, n, 4))
        B = A.copy()
        A[i, nbr[i, j]] = a[i, j]
        B[i, nbr[i, j]] = b[i, j]
        y = np.einsum("ijc,jcp->icp", A, v) * 0.07
        x = np.einsum("icp,jcp->ijc", u, v) * 0.053 + np.einsum("iuc,juc->ijc", A, B) * 0.16
        return (x[i, nbr[i, j]] ** 2).sum() + (y**2).sum()

    args = [t.astype(float) for t in (a, b, u, v)]
    assert np.isclose(float(o.numpy(val)), direct(*args), rtol=1.0e-5)
    for k0, grad in enumerate(g):
        delta = rng.standard_normal(args[k0].shape)
        h = 2.0e-6
        if k0 <= 1:
            delta[~mask] = 0
        high = args.copy()
        low = args.copy()
        high[k0] = args[k0] + h * delta
        low[k0] = args[k0] - h * delta
        fd = (direct(*high) - direct(*low)) / (2 * h)
        assert abs(float((o.numpy(grad) * delta).sum()) - fd) < 2.0e-5 * max(1.0, abs(fd))


@pytest.mark.parametrize("n", [64, 96])
def test_explicit_cross_product(device, n):
    o = device
    cfg = Config()
    b = preprocess(o, make(n))
    s = support(o, b)
    rng = np.random.default_rng(n)
    valid = o.numpy(b["valid"])
    a, c = [
        (0.16 * rng.normal(size=(*valid.shape, 16)) * valid[..., None]).astype("f")
        for _ in range(2)
    ]
    out = o.numpy(triangle(o, o.array(a), o.array(c), s, cfg))

    def matrix(x):
        if s.layout.dense:
            return x
        p = s.layout.p
        i, j = np.where(o.numpy(s.valid))
        piv = o.numpy(s.piv)
        col = x[:, :p].moveaxis(2, 0) if hasattr(x, "moveaxis") else np.moveaxis(x[:, :p], 2, 0)
        row = np.moveaxis(x[:, p : p * 2], 2, 0).swapaxes(1, 2)
        w = col[:, piv, :]
        h = w.swapaxes(1, 2)
        eps = cfg.ridge * ((w * w).mean(-1).sum(-1) + 1.0e-4)
        inv = np.linalg.solve(h @ w + eps[:, None, None] * np.eye(p), h)
        z = np.moveaxis(col @ inv @ row, 0, 2)
        z[i, o.numpy(s.nbr)[i, j]] = x[i, 2 * p + j]
        return z

    ref = np.einsum("ilc,jlc->ijc", matrix(a.astype(float)), matrix(c.astype(float)))
    if not s.layout.dense:
        piv = o.numpy(s.piv)
        nbr = o.numpy(s.nbr)
        near = ref[np.arange(n)[:, None], nbr] * o.numpy(s.valid)[..., None]
        ref = np.concatenate((ref[:, piv], ref[piv].swapaxes(0, 1), near), axis=1)
    assert np.max(abs(ref - out)) < 4.0e-6
