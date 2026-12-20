# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
import pytest

from omega.condensation import candidates, reciprocal, score
from omega.config import Config
from omega.data import fixture, prepare
from omega.geometry import cutoff, orient, repulsive, torque, volume
from omega.model import initialize
from omega.objective import fape, proper_rotation, tangent_rmsd
from omega.pairs import support
from omega.transport import exp_se3, geodesic, prefix, relative


def _rotation(rng):
    r, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    if np.linalg.det(r) < 0:
        r[:, 2] *= -1
    return r.astype("f")


def test_screw_chain(ops, rng):
    o = ops
    cfg = Config()
    b = o.convert(prepare(fixture(97, task="R1"), "R1", cfg))
    screw = rng.normal(size=(97, 8, 6)).astype("f") * 0.2
    screw[0] = 0
    rot, translation = exp_se3(o, o.array(screw))
    r, t = prefix(o, rot, translation, b["jumps"])
    rr, tt, x, y = map(o.numpy, (rot, translation, r, t))
    up = o.numpy(b["jumps"][0])
    assert np.max(abs(rr @ rr.swapaxes(-1, -2) - np.eye(3))) < 1e-5
    np.testing.assert_allclose(np.linalg.det(rr), 1, atol=1e-5)
    np.testing.assert_allclose(x, x[up] @ rr, atol=2e-6)
    np.testing.assert_allclose(y, y[up] + (x[up] @ tt[..., None])[..., 0], atol=3e-6)
    assert np.unique(o.numpy(b["kind"])).size >= 2


def test_screw_zero_is_differentiable(ops, grad):
    o = ops

    def f(x):
        r, t = exp_se3(o, x)
        return t.sum() + r.sum()

    _, (g,) = grad(f, np.zeros((2, 6), "f"))
    np.testing.assert_array_equal(g, np.array([[0, 0, 0, 1, 1, 1]] * 2))


def test_tree_geodesic(ops):
    o = ops
    cfg = Config()
    ex = fixture(31)
    b = o.convert(prepare(ex, "A", cfg))
    path = geodesic(o, b, o.ids(31)[:, None], o.ids(31)[None, :])
    up = o.numpy(b["jumps"][0])
    graph = np.full((31, 31), 1e4)
    graph[up, np.arange(31)] = graph[np.arange(31), up] = 1
    np.fill_diagonal(graph, 0)
    for k in range(31):
        graph = np.minimum(graph, graph[:, k, None] + graph[k, None, :])
    np.testing.assert_array_equal(o.numpy(path), graph)


def test_relative_phase_translation(ops):
    o = ops
    rows = []
    for n, start in ((50, 2), (96, 11)):
        ex = fixture(n)
        ex["chords"] = np.empty((0, 2), "i")
        b = o.convert(prepare(ex, "A", Config()))
        ids = o.ids(10) + start
        rows.append(o.numpy(relative(o, b, ids[:, None], ids[None, :])))
    np.testing.assert_allclose(*rows, atol=1e-6)


def test_proper_fit_and_reflection(ops, rng, grad):
    o = ops
    x = rng.normal(size=(19, 3)).astype("f")
    r = _rotation(rng)
    y = x @ r + 3.0
    rot = o.numpy(proper_rotation(o, o.array(x), o.array(y)))
    np.testing.assert_allclose(rot, r, atol=2e-5)
    assert np.linalg.det(rot) > 0.9999
    assert o.numpy(tangent_rmsd(o, o.array(x), o.array(-y))) > 0.1
    stars = np.stack([np.roll(np.arange(len(x)), j) for j in [1, 2, 3]], axis=1)
    ids = o.array(stars, o.index)
    v = volume(o, o.array(x), ids)
    np.testing.assert_allclose(o.numpy(volume(o, o.array(y), ids)), o.numpy(v), atol=2e-6)
    np.testing.assert_allclose(o.numpy(volume(o, o.array(-x), ids)), -o.numpy(v), atol=2e-6)
    aligned = orient(o, o.array(-x), ids, o.xp.tanh(v), o.ids(len(x)) >= 0, 1.0)
    np.testing.assert_array_equal(o.numpy(aligned), x)


def test_gauge_and_envelope_gradient(ops, rng, grad):
    o = ops
    n = 21
    x, y, v = rng.normal(size=(3, n, 3)).astype("f")
    target = o.array(y)
    _, (g,) = grad(lambda u: tangent_rmsd(o, u, target), x)

    def value(z):
        a, b = z - z.mean(0), y - y.mean(0)
        u, s, w = np.linalg.svd(a.T @ b)
        u[:, -1] *= np.sign(np.linalg.det(u @ w))
        return np.sqrt(np.mean(np.sum((a @ u @ w - b) ** 2, axis=1)))

    xx = x.astype(float)
    ref = (value(xx + 1e-4 * v) - value(xx - 1e-4 * v)) / 2e-4
    np.testing.assert_allclose((g * v).sum(), ref, atol=5e-5)
    cfg = Config()
    b = o.convert(prepare(fixture(n), "A", cfg))
    s = support(o, b)
    fit = lambda z: fape(o, b, o.array(z), target, s.columns(o), s.mask(o), cfg)
    np.testing.assert_allclose(o.numpy(fit(x)), o.numpy(fit(x @ _rotation(rng) + 3)), atol=1e-4)


def test_torque_is_volume_gradient(ops, rng, grad):
    o = ops
    n = 25
    b = o.convert(prepare(fixture(n), "A", Config()))
    x = rng.normal(size=(n, 3)).astype("f")
    chi = o.array(rng.normal(size=n).astype("f"))
    valid = b["star_valid"]

    def energy(u):
        v = o.xp.tanh(volume(o, u / 1.5, b["stars"]))
        return 0.5 * ((v - chi) ** 2 * o.float(valid)).sum()

    _, (g,) = grad(energy, x)
    result = o.numpy(torque(o, o.array(x), b["stars"], chi, valid, 1.5))
    np.testing.assert_allclose(g, result, atol=2e-6)
    np.testing.assert_allclose(result.sum(0), np.zeros(3), atol=1e-6)


@pytest.mark.parametrize("n", [20, 109])
def test_multivalent_coverage_and_no_bond_push(ops, n):
    o = ops
    ex = fixture(n, task="R2")
    ex["chords"] = np.concatenate([ex["chords"], [[0, 3], [0, 4], [0, 5]]])
    ex["matching"] = np.array([[0, 1]])
    b = o.convert(prepare(ex, "R2", Config()))
    s = support(o, b)
    j = s.columns(o)
    minimum = o.numpy(cutoff(o, b, j))
    push = o.numpy(repulsive(o, o.zeros(j.shape) + 0.95, cutoff(o, b, j)))
    row = o.numpy(j)
    for i, k in ex["chords"]:
        if k not in row[i]:
            i, k = k, i
        assert k in row[i]
        assert np.all(minimum[i, row[i] == k] == 0)
        assert np.all(push[i, row[i] == k] == 0)
    assert push.max() > 0


def test_condensation_uses_state_sequence_and_space(ops, rng):
    o = ops
    cfg = Config.small()
    b = o.convert(prepare(fixture(28, task="R1"), "R1", cfg))
    w = o.convert(initialize(cfg))
    s = support(o, b)

    def a(*shape):
        return o.array(rng.normal(size=shape).astype("f"))

    h = a(28, s.layout.slots, 2 * cfg.width)
    node = a(28, cfg.node)
    pos = a(28, cfg.views, 3) * 5
    idx, ok = candidates(o, b, pos, s, cfg)

    def run(batch=b, z=h, space=pos):
        return o.numpy(score(o, batch, node, z, space, s, w, cfg, idx))

    base = run()
    for changed in [run(z=-h), run(batch=b | {"feats": -b["feats"]}), run(space=3 * pos)]:
        assert np.max(abs(base - changed)) > 1e-4
    selected, _, accepted = reciprocal(o, idx, ok, o.array(base), cfg.dynamic)
    y = o.numpy(selected)
    for i, adj in enumerate(y):
        live = adj[adj >= 0]
        assert len(set(live)) == len(live)
        assert all(i in y[j] for j in live)
    idx2, _, _ = reciprocal(o, idx, ok, o.zeros(idx.shape), cfg.dynamic)
    assert (o.numpy(idx2) == -1).all()


def test_input_whitelist():
    cfg = Config.small()
    x = fixture(32, task="R1")
    b = prepare(x, "R1", cfg)
    x.update(X=np.full((32, 3), np.nan), contacts=[(0, 20)], matching=[[1, 4]])
    z = prepare(x, "R1", cfg)
    for key in b:
        if isinstance(b[key], np.ndarray):
            np.testing.assert_array_equal(b[key], z[key])
    x["feats"][0, 0] = np.nan
    with pytest.raises(ValueError):
        prepare(x, "R1", cfg)


@pytest.mark.parametrize("scale", [1.4, 6.0])
def test_volume_force_adjoint(ops, rng, grad, scale):
    o = ops
    n = 48
    b = o.convert(prepare(fixture(n), "A", Config()))
    x = rng.normal(size=(n, 3)).astype("f") * scale
    chi = rng.normal(size=n).astype("f")
    seed = o.array(rng.normal(size=(n, 3)).astype("f"))

    def energy(x, c):
        f = torque(o, x, b["stars"], c, b["star_valid"], scale)
        return (seed * f).sum()

    _, (dx, dc) = grad(energy, x, chi)
    # Independent double-precision directional derivative of the force.
    v = rng.normal(size=x.shape)
    z = rng.normal(size=chi.shape)
    indices = o.numpy(b["stars"])

    def reference(p, c):
        edges = (p[indices] - p[:, None]) / scale
        jac = np.cross(edges[:, [1, 2, 0]], edges[:, [2, 0, 1]])
        value = np.tanh(np.linalg.det(edges) / 6)
        g = (value - c) * (1 - value**2) / (6 * scale)
        s = o.numpy(seed).astype(float)
        return (jac * (s[indices] - s[:, None]) * g[:, None, None]).sum()

    h = 1e-5
    expected = (reference(x + h * v, chi + h * z) - reference(x - h * v, chi - h * z)) / (2 * h)
    np.testing.assert_allclose((dx * v).sum() + (dc * z).sum(), expected, rtol=3e-5, atol=1e-5)
    np.testing.assert_allclose(dx.sum(0), 0, atol=2e-6)
