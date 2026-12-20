# (c) 2026 Vlad-Andrei Pomirleanu
import ast, inspect
from pathlib import Path
import numpy as np
import pytest
from xi import algebra
from xi.trunk import initialize, opm, sample_waves
from xi.connection import cayley, orient, oriented, poisson
from xi.observations import host, reliability, incidence
from xi.junction import tropical, promote, initial
from xi.model import forward
from duality import example, measure
from compare import capture


@pytest.mark.parametrize("n", [20, 32, 48, 57, 81])
def test_morita_and_scrambling(ops, n):
    row = measure(ops, n)
    for name in ("padding", "duality"):
        if name in row:
            assert max(row[name].values()) < 1.0e-6
    assert row["scramble"]


def test_no_pivot():
    for name in ("algebra", "trunk", "junction", "capacity", "tiles", "kernels"):
        tree = ast.parse((Path(algebra.__file__).parent / (name + ".py")).read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                assert getattr(node.func, "attr", "") not in {
                    "pinv",
                    "inv",
                    "inverse",
                    "solve",
                    "lstsq",
                    "cholesky",
                }


def test_off_diagonal(ops):
    o = ops
    n = 20
    a = example(n)
    b = {**a, "M": a["M"].copy()}
    b["M"][:, 3] *= -1.0
    v, w = host(a), host(b)
    diag = np.arange(n)
    assert np.array_equal(v["opm"][diag, diag], w["opm"][diag, diag])
    assert np.array_equal(v["raw"], w["raw"])
    assert np.any(v["opm"][3] != w["opm"][3])
    z = initialize()
    y = o.array(np.pad(a["X"], ((0, 12), (0, 0))))
    # Isolate the active cross-block. Hold both wave factors fixed.
    ref = capture(o, o.convert(v), z, y, -1.0)
    changed = capture(o, o.convert({**v, "opm": w["opm"]}), z, y, -1.0)
    direct = capture(o, o.convert(w), z, y, -1.0)
    for q in (changed, direct):
        for key in ("X", "d0", "g_opm"):
            assert np.max(abs(ref[key] - q[key])) > 1e-8


def test_sample_blocks(ops):
    o = ops
    n = 23
    v = host(example(n))
    indices = o.array(np.tile(np.arange(32), (32, 1)), o.index)
    m = o.array(v["modes"])
    pieces = sample_waves(o, m)
    z = sum(a @ b.swapaxes(-1, -2) for a, b in pieces)
    assert len(pieces) == 4 and pieces[0][0].shape[-1] == 16
    assert np.max(np.abs(o.numpy(z).transpose(1, 2, 0) - v["opm"])) < 1e-6
    assert np.max(np.abs(o.numpy(opm(o, m, indices)) - v["opm"])) < 1.0e-6


def test_cayley(ops):
    omega = np.random.default_rng(59).normal(size=(1024, 3)).astype("f")
    omega *= np.geomspace(0.001, 1.0e4, 1024).astype("f")[:, None]
    r = ops.numpy(cayley(ops, ops.array(omega))).astype(float)
    assert np.linalg.norm(r.transpose(0, 2, 1) @ r - np.eye(3), axis=(1, 2)).max() < 1.0e-6
    assert np.max(abs(np.linalg.det(r) - 1.0)) < 1.0e-6


@pytest.mark.parametrize("n", [4, 24])
def test_mirror(ops, n):
    o = ops
    t = np.arange(n) * 0.85
    x = (
        np.column_stack((np.cos(t), np.sin(t), 0.4 * t))
        if n > 4
        else np.vstack((np.zeros((1, 3)), np.eye(3)))
    )
    x = (x - x.mean(0)).astype("f")
    stars = (np.arange(n)[:, None] + np.arange(1, 4)[None, :]) % n
    valid = np.arange(n) < n - 3
    b = o.convert(incidence(stars, valid, {}, n, True))
    y = o.array(x)
    target = oriented(o, b, y[:, None])[0][..., 0]
    assert np.min(np.abs(o.numpy(target)[valid, 0])) > 1e-4
    reversed_x = o.array(x * np.array([-1.0, 1.0, 1.0], "f"))
    fixed = o.numpy(orient(o, b, reversed_x, target, 1.0))
    restored = fixed * np.array([1.0, -1.0, -1.0], "f")
    assert np.max(abs(restored - x)) < 1e-6
    assert np.array_equal(o.numpy(orient(o, b, y, target, 1.0)), x)


def test_ladder(ops):
    f = np.ones((80, 20), "f")
    edges = [(3, 62), (4, 61), (7, 32), (8, 33), (15, 76)]
    q = reliability(f, edges)
    assert 0.0 < q[15, 76] < 0.25 < 0.96 < min(q[e] for e in edges[:-1]) <= 1.0
    assert set(reliability(f, edges, True).values()) == {1.0}


def test_tropical_insertion(ops):
    o = ops
    n = 80
    g = np.broadcast_to(np.arange(n), (n, n)).copy()
    i, j, k = 3, 75, 31
    d = np.full((n, n), 30.0, "f")
    local = np.eye(n, dtype=bool)
    for a, b in ((i, k), (k, j)):
        d[a, b] = d[b, a] = 3.0
        local[a, b] = local[b, a] = True
    assert not local[i, j] and d[i, j] > 8.0
    h = o.array(np.exp(-0.36 * d))
    result = tropical(o, h, o.array(local), o.array(np.zeros(n, bool)), o.array(np.ones(n, "f")))
    assert abs(float(o.numpy(result)[i, j]) - 6.0) < 1e-5
    _, target, valid = promote(o, -result, o.array(g, o.index), o.array(~local))
    for a, b in ((i, j), (j, i)):
        assert b in o.numpy(target)[a, o.numpy(valid)[a]]
    e = example(n)
    b = o.convert(host(e))
    z = forward(o, o.convert(initialize()), b, -1.0)
    j = o.numpy(z["index"])[:, 24:]
    valid = o.numpy(z["mask"])[:, 24:] > 0.0
    fixed = o.numpy(b["fixed"])
    assert valid.any() and j.shape[1] == 8
    for a, c in zip(*np.where(valid)):
        k = j[a, c]
        assert abs(a - k) >= 12 and k not in fixed[a]
        assert a in j[k, valid[k]]


@pytest.mark.parametrize("n", [20, 81])
def test_woodbury(ops, n):
    o = ops
    b = host(example(n))
    t = (
        np.diag(b["diag"].astype(float))
        + np.diag(b["off"].astype(float), 1)
        + np.diag(b["off"].astype(float), -1)
    )
    u = b["u"].astype(float)
    a = t + u @ u.T
    assert np.linalg.eigvalsh(a)[0] > 0
    y = np.random.default_rng(91 + n).normal(size=(len(t), 3)).astype("f")
    x = o.numpy(poisson(o, o.convert(b), o.array(y)))
    assert np.linalg.norm(a @ x - y) / np.linalg.norm(y) < 1e-5


@pytest.mark.parametrize("n", [20, 72])
def test_metric_projection(ops, n):
    from xi.model import stress_projection

    o = ops
    rng = np.random.default_rng(814 + n)
    raw = rng.normal(size=(n, 10)).astype("f")
    seed = rng.normal(size=(n, 4, 3)).astype("f")
    target = np.linalg.norm(raw[:, None] - raw[None, :], axis=-1)
    first = np.linalg.norm(seed[:, None] - seed[None, :], axis=-1)
    final = o.numpy(stress_projection(o, o.array(seed), o.array(target), o.array(np.ones(n, "f"))))
    d = np.sqrt(((final[:, None] - final[None, :]) ** 2).sum(-1) + 1.0e-6)
    lhs = (d * target[:, :, None]).astype(float).sum((0, 1))
    rhs = (d * d).astype(float).sum((0, 1))
    assert np.max(abs(lhs / rhs - 1.0)) < 1.0e-6
    assert np.all(
        ((d - target[..., None]) ** 2).sum((0, 1)) < ((first - target[..., None]) ** 2).sum((0, 1))
    )


@pytest.mark.parametrize("task,n", [("A", 81), ("D", 64), ("R1", 48), ("R2", 20)])
def test_scrambled_inference(ops, task, n):
    from omega.data import fixture
    from xi.observations import preprocess

    o = ops
    ex = fixture(n, seed=235, task=task)
    x = np.arange(3 * n, dtype="f").reshape(n, 3)
    weights = o.convert(initialize(1))
    inputs = []
    predictions = []
    for y in (x, np.full_like(x, np.nan)):
        b = preprocess(o, {**ex, "X": y}, task)
        z = forward(o, weights, b, -1.0, False)
        o.finite(z)
        inputs.append({k: (v if k == "task" else o.numpy(v).tobytes()) for k, v in b.items()})
        predictions.append({k: o.numpy(v).tobytes() for k, v in z.items()})
    assert inputs[0] == inputs[1]
    assert predictions[0] == predictions[1]
