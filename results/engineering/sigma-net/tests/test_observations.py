# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
import pytest
from scipy.spatial.distance import cdist
from inputs import dataset, SETS
from sigma.observations import prepare, schur
from sigma.priors import screw, proper, preconditioner
from sigma.config import Config


def test_screw_metric_and_orientation():
    x = screw(7)
    a, b = x[:, 0], x[:, 1]
    for v, target in (
        (a[1:] - a[:-1], 5.9),
        (a - b, 15.15),
        (a[1:] - b[:-1], 13.25),
        (a[:-1] - b[1:], 17.80),
    ):
        assert np.max(abs(np.linalg.norm(v, axis=1) - target)) < 1e-12
    x = x.reshape(-1, 3)
    y = proper(x, -x)
    assert np.max(abs(cdist(x, x) - cdist(y, y))) < 1.0e-11

    def det(x):
        return np.linalg.det(x[[1, 2, 3]] - x[0])

    assert abs(det(x) - det(y)) < 1.0e-10 and det(x) * det(-x) < 0


@pytest.mark.parametrize("n", [37, 80, 81, 251])
def test_schur(n):
    f = np.random.default_rng(n).normal(size=(n, 19))
    piv = schur(f, 8)
    x = f / np.sqrt((f * f).mean(0) + 0.025)
    gram = x @ x.T
    chosen = []
    for i in piv:
        assert i == np.argmax(np.diag(gram))
        gram -= np.outer(gram[:, i], gram[i]) / gram[i, i]
        chosen.append(i)
    assert len(set(chosen)) == 8
    assert np.array_equal(schur(np.zeros((n, 7)), 8), np.arange(8))


@pytest.mark.parametrize("n", [12, 81, 265])
def test_woodbury(n):
    rng = np.random.default_rng(n)
    chain = rng.integers(0, 2, n - 1)
    pairs = [(i, n - 1 - i) for i in range(n // 3)]
    d = np.diff(np.eye(n), axis=0)
    v = np.eye(n)[[i for i, j in pairs]] - np.eye(n)[[j for i, j in pairs]]
    mat = np.eye(n) + 1.55 * d.T @ (chain[:, None] * d) + 3.5 * v.T @ v
    b, z, c, *_ = preconditioner(n, chain, pairs, 1.55, 3.5)
    assert np.max(abs(mat @ (b - z @ c) - np.eye(n))) < 1.0e-6
    assert np.max(abs(mat @ b - np.eye(n))) > 1.0e-2


@pytest.mark.parametrize("task", SETS)
def test_observation_shapes(task):
    e = dataset(task)["val"][0]
    b = prepare(e, task)
    n = len(e["feats"])
    l = b["layout"]
    assert l.dense == (n <= 80) and b["node"].shape == (n, 48)
    assert b["edge"].shape == (n, l.slots, 24)
    assert np.max(abs(b["prior"] - b["prior"].T)) < 1.0e-5
    assert np.isfinite(b["initial"]).all() and np.all(b["edge"][~b["valid"]] == 0)
    if task in ("R1", "Scratch"):
        assert not np.any((b["ranks"] > 0) & (~b["active"]))
        alt = prepare({"feats": e["feats"][:, :4]}, task)
        assert np.array_equal(b["initial"], alt["initial"])


@pytest.mark.parametrize("n", [64, 80, 81, 128, 256])
def test_proposals_injected(n):
    e = {"feats": np.eye(4)[np.random.default_rng(n).integers(0, 4, n)]}
    b = prepare(e, "R1")
    if n <= 80:
        assert np.array_equal(b["inject"][..., 0].astype(bool), b["active"])
    else:
        lookup = b["lookup"]
        assert np.max(lookup[b["active"]]) < b["valid"].size
        assert np.min(b["inject"][..., 0].ravel()[lookup[b["active"]]]) == 1.0
        assert np.min(lookup[b["bond"]]) >= 0
    assert b["active"].sum() > 0 and b["active"].sum(1).max() <= Config().dynamic
    assert not np.any(prepare(e, "R1", Config(faces=False))["inject"])


@pytest.mark.parametrize("n", [37, 84, 256])
def test_elastic_covariance(n):
    from sigma.priors import covariance, elastic_seed

    rng = np.random.default_rng(n)
    x = np.zeros((n, 20), "f")
    x[:, 13] = rng.integers(0, 2, n)
    links = [(4, 28), (5, 27), (6, 26)]
    bridges = [(7, 22), (11, 34)]
    op = covariance(x, links, bridges)
    w = 1.0 + 1.4 * x[:-1, 13].astype(float) * x[1:, 13]
    d = np.diff(np.eye(n), axis=0)
    free = d.T @ (w[:, None] * d) + 0.02 * np.eye(n)
    a = free.copy()
    for group, k in ((links, 0.15), (bridges, 0.75)):
        for i, j in group:
            u = np.eye(n)[i] - np.eye(n)[j]
            a += k * np.outer(u, u)
    h = np.linalg.solve(a, free)
    dist = np.r_[0.0, np.cumsum(1.0 / w)]
    g = np.minimum(dist[:, None], dist[None, :])
    proj = np.eye(n) - 1 / n
    expected = h @ proj @ g @ proj @ h.T
    z = rng.standard_normal((n, 4))
    np.testing.assert_allclose(op @ z, expected @ z, rtol=1.0e-10, atol=2.0e-10)
    c = elastic_seed(x, links, bridges)
    q = c / np.linalg.norm(c, axis=0)
    vals = np.linalg.eigvalsh(expected)[-3:][::-1]
    assert np.max(abs(expected @ q - q * vals)) < 1.0e-6
    assert np.array_equal(c, elastic_seed(x, links, bridges))
