# (c) 2026 Vlad-Andrei Pomirleanu
"""Geometric and combinatorial witnesses independent of any evaluation labels."""

import numpy as np
import pytest
from scipy.spatial.distance import cdist
from types import SimpleNamespace
from theta.config import Config
from theta.teichmuller import step, junctions, weld, decorate, metric_graph, apply_metric
from theta.priors import screw, proper
from theta.chirality import gauge, coarse
from theta.ribbon import decompose
from theta.holonomy import sectors, shift2, propose, screw_field, OFFSETS
from theta.ensemble import modes
from theta.plaquette import inverse, smooth
from patch_check import measure
from theta_scramble import scramble


def fixture(n=64, length=3):
    mates = np.full(n, -1, np.int32)
    for start in (2, 18):
        for k in range(length):
            i, j = start + k, start + 15 - k
            mates[i], mates[j] = j, i
    return decompose(mates), mates


@pytest.mark.parametrize("p", [-3, 1, 2, 7])
def test_screw_action(p):
    t = step(p)
    assert np.allclose(t @ step(-p), np.eye(4), atol=1.0e-12)
    assert abs(np.linalg.det(t[:3, :3]) - 1) < 1.0e-13
    q = screw(12)
    a = q[4] @ t[:3, :3].T + t[:3, 3]
    assert np.max(abs(a - q[4 + p])) < 1.0e-11


@pytest.mark.parametrize("n,length,expected", [(64, 2, 1), (75, 2, 1), (76, 2, 0), (95, 3, 1)])
def test_flush_weld(n, length, expected):
    g, _ = fixture(n, length)
    seams, bodies = weld(g.stacks, junctions(g))
    assert len(seams) == expected
    if not expected:
        return
    assert len(bodies) == 1
    row = bodies[0]
    x = np.zeros((n, 3))
    x[row] = screw(len(row))
    i, j = seams[0].opposite
    assert 5.5 <= np.linalg.norm(x[i] - x[j]) <= 6.5
    for part in g.stacks:
        ideal = screw(len(part)).reshape(-1, 3)
        placed = x[part.ravel()]
        assert np.max(abs(cdist(placed, placed) - cdist(ideal, ideal))) < 1.0e-5
        assert np.max(abs(proper(ideal, placed) - placed)) < 1.0e-5


@pytest.mark.parametrize("weight", [3.6, 4.2, 4.8])
def test_open_boundary(weight):
    g, m = fixture()
    x = np.ones(len(m), int)
    x[:2] = 2
    edges, h, dec = decorate(g, x, weight)
    assert edges and np.max(abs(h - weight)) < 1.0e-12
    expected = set(np.flatnonzero(g.body >= 0))
    assert all(not expected.intersection(t) for t in edges)
    v = SimpleNamespace(
        pairs=np.column_stack((np.where(m > np.arange(len(m)))[0], m[m > np.arange(len(m))]))
    )
    base = metric_graph(len(m), v, SimpleNamespace(edges=(), lengths=(), seams=()))
    q = SimpleNamespace(edges=edges, lengths=h, seams=(), cylinders=g.stacks)
    alt = metric_graph(len(m), v, q)
    assert np.max(alt - base) < 1.0e-10 and np.max(base - alt) > 1.0
    d, _ = apply_metric(alt.copy(), np.zeros_like(alt), q)
    for row in g.stacks:
        template = screw(len(row)).reshape(-1, 3)
        assert np.max(abs(d[np.ix_(row.ravel(), row.ravel())] - cdist(template, template))) < 1.0e-7


@pytest.mark.parametrize("seed", [1, 2, 3, 4])
def test_coarse_parity(seed):
    rng = np.random.default_rng(seed)
    g, _ = fixture()
    y = rng.normal(size=(len(g.body), 3))
    for k, row in enumerate(g.stacks):
        u, _, v = np.linalg.svd(rng.normal(size=(3, 3)))
        u[:, -1] *= np.linalg.det(u @ v)
        y[row] = screw(len(row)) @ (u @ v) + np.array([k * 18.0, 0.0, 0.0])
    upright, c = gauge(-y, g.stacks)
    assert c > 0.99 and np.allclose(upright, y)
    assert np.allclose(gauge(y, g.stacks)[0], upright)
    mat, stars, live = coarse(g)
    assert live.any() and np.allclose(mat.sum(1), 1.0)


def test_full_contacts():
    g, _ = fixture()
    pair = sectors(g, np.zeros((len(g.body), len(g.body))))
    assert set(np.unique(pair)) == set(range(5))
    i, j = np.where(np.triu(np.ones_like(pair), 12))
    self = (g.body[i] == g.body[j]) & (g.body[i] >= 0)
    assert np.array_equal(pair[i, j] == 0, self)
    mixed = (g.body[i] < 0) ^ (g.body[j] < 0)
    assert np.all(pair[i[mixed], j[mixed]] == 3)
    assert len(set((g.face[i[mixed]] == g.face[j[mixed]]).tolist())) == 2


@pytest.mark.parametrize("seed", [0, 2, 11])
def test_handed_offsets(seed):
    u = np.zeros((72, 72))
    u[13, 49] = u[49, 13] = 1.0
    weights = np.random.default_rng(seed).uniform(0.5, 2.0, 6)
    field = screw_field(u, weights)
    assert not field[13, 49] and np.array_equal(field, field.T)
    for a, b in OFFSETS:
        assert field[13 + a, 49 + b] > 0 and field[13 - a, 49 - b] == 0.0
    z = np.zeros_like(u)
    z[0, 0] = 1.0
    assert not np.any(shift2(z, -1, -1))


@pytest.mark.parametrize("n", [64, 75, 85, 128, 171, 267])
def test_thermodynamic_rank(n):
    x = np.random.default_rng(n).integers(4, size=n)
    v = propose(x, Config())
    f = modes(v)
    assert f.shape == (n, 64, 4)
    assert np.linalg.matrix_rank(f.transpose(0, 2, 1).reshape(4 * n, 64)) >= 32
    assert np.linalg.matrix_rank(f.reshape(n, 256)) >= 32
    j = f[:, :, 0] @ f[:, :, 0].T - f[:, :, 1] @ f[:, :, 1].T
    assert np.max(abs(v.mass - j)) < 2.0e-6
    assert np.max(v.mass.sum(1) - v.part.open) < 1.0e-6
    assert np.array_equal(f, modes(v))


def test_coherent_patch(device):
    r = measure(device)
    assert r["disjoint"] == 2 and r["plaques"] == 4
    assert min(r["initial"]) > 16.0 and max(r["distances"]) < 7.5 and r["sheet"] > 0


def test_smoothing(device):
    o = device
    h = np.zeros((24, 24), "f")
    h[2, 16] = 1
    z = o.numpy(smooth(o, o.array(h), o.array(h > 0), 0.5, 0.8))
    assert np.isclose(z.sum(), 6.2) and np.isclose(z[1, 16], 0.8) and z[1, 15] == 0.5


def test_schur(device):
    o = device
    z = np.random.default_rng(16).standard_normal((4, 27, 6)) * 0.1
    h = z @ z.swapaxes(-1, -2) + 0.08 * np.eye(27)
    a = o.numpy(inverse(o, o.array(h.astype("f"))))
    assert np.max(abs(a @ h - np.eye(27))) < 1.0e-5


def test_theta_target_invariance(device):
    checks = scramble(device)
    assert len(checks) == 5
    assert all(len(k) == 3 and all(v["changed_bits"] == 0 for v in k) for k in checks.values())


@pytest.mark.parametrize("seed", [17, 31, 127, 1011])
def test_partition_oracle(seed):
    from test_partition import enumerate_valid
    from theta.partition import inside

    x = np.random.default_rng(seed).integers(4, size=16)
    u = inside(x)
    cases = enumerate_valid(x)
    z = sum(cases.values())
    assert abs(u.log_z - np.log(z)) < 1.0e-11
    p = np.zeros_like(u.p, dtype=float)
    for structure, weight in cases.items():
        for i, j in structure:
            p[i, j] += weight / z
            p[j, i] += weight / z
    assert np.max(abs(p - u.p)) < 1.0e-6
    assert np.max(abs(1.0 - p.sum(1) - u.open)) < 1.0e-6
    assert abs(u.log_mode - np.log(max(cases.values()))) < 1.0e-11
