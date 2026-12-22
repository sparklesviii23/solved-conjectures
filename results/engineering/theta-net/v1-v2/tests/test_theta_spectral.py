# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
from types import SimpleNamespace
import pytest
from scipy.spatial.distance import cdist
from theta.spectral import anchored, dense_centered, qr_frame, proper_pair
from omega.pairs import Support
from theta.model import initialize, count
from theta.config import Config
from inputs import dataset, SETS


@pytest.mark.parametrize("seed", [1, 2, 3])
def test_centered_qr(device, seed):
    o = device
    y = np.random.default_rng(seed).standard_normal((90, 3)).astype("f")
    q = o.numpy(qr_frame(o, o.array(y)))
    assert np.max(abs(q.T @ q - np.eye(3))) < 1.0e-6
    assert np.max(abs(q @ q.T @ y - y)) < 3.0e-6


@pytest.mark.parametrize("seed", [1, 2, 3])
def test_rotation(device, seed):
    o = device
    rng = np.random.default_rng(seed)
    y = rng.normal(size=(92, 3)).astype("f")
    u, _, v = np.linalg.svd(rng.normal(size=(3, 3)))
    x = (y @ (u @ v)).astype("f")
    first, target, r = proper_pair(o, o.array(x), o.array(y))
    assert np.max(abs(o.numpy(first) - o.numpy(target))) < 3.0e-6
    assert abs(np.linalg.det(o.numpy(r)) - 1.0) < 2.0e-6


@pytest.mark.parametrize("n", [65, 256, 600])
def test_anchored_action(device, n):
    o = device
    rng = np.random.default_rng(16)
    # This full-rank affine sample includes the origin, three axes and their antipode.
    y = rng.normal(size=(n, 3))
    y[:5] = np.vstack((np.zeros((1, 3)), np.eye(3), -np.ones((1, 3))))
    mat = cdist(y, y) ** 2
    assert np.linalg.matrix_rank(mat[:5, :5]) == 5
    v = rng.normal(size=(n, 3)).astype("f")
    links = np.arange(n) ^ 1
    links[links >= n] = n - 1
    nbr = links[:, None]
    valid = (nbr >= 5) & (np.arange(n)[:, None] >= 5) & (nbr != np.arange(n)[:, None])
    s = Support(
        SimpleNamespace(n=n, p=5, k=1, dense=False),
        o.ids(5),
        o.array(nbr.astype("i"), o.index),
        o.array(valid),
        o.ids(n),
        None,
    )
    field = np.column_stack((mat[:, :5], mat[np.arange(n), links])).astype("f")
    ref = o.numpy(dense_centered(o.array(mat.astype("f")), o.array(v)))
    ans = o.numpy(anchored(o, o.array(field), s, ridge=1.0e-10)(o.array(v)))
    assert np.max(abs(ref - ans)) / np.max(abs(ref)) < 1.0e-5


@pytest.mark.parametrize("key", SETS)
def test_development_stream(key):
    d = dataset(key)
    assert set(d) == {"train", "val"}
    for rows in d.values():
        assert all(e["feats"].shape[0] == e["N"] and np.isfinite(e["X"]).all() for e in rows)


def test_shape_count():
    assert 740000 <= count(initialize(0, Config())) <= 765000
