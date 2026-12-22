# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
import pytest

from omega.config import Config
from omega.data import fixture, prepare
from omega.dyadic import segment_sum
from omega.training import Trainer


@pytest.mark.parametrize("n", [20, 80, 81, 97])
def test_graph_landmarks(ops, n):
    ex = fixture(n, task="R2")
    b = prepare(ex, "R2", Config())
    expected = abs(np.arange(n)[:, None] - b["piv"])
    np.testing.assert_array_equal(b["paths"], expected)
    assert b["tree_paths"].size == (n * n if n <= 80 else 0)
    assert np.isfinite(b["probe"]).all()
    assert abs(b["probe"]).max() <= 1


@pytest.mark.parametrize("n,k,width", [(20, 4, 3), (48, 1, 72), (5, 6400, 3), (96, 9, 4)])
def test_integer_segments(ops, rng, n, k, width):
    o = ops
    count = k * n if k < 10 else k
    ind = rng.integers(0, n - 1, size=count, dtype=np.int32)
    values = rng.normal(size=(count, width)).astype("f")
    e = int(np.frexp(np.max(abs(values)))[1])
    q = np.trunc(np.ldexp(values.astype("d"), 30 - e)).astype("i8")
    totals = np.zeros((n, width), "i8")
    np.add.at(totals, ind, q)
    ref = np.ldexp(totals.astype("f"), e - 30)
    for order in (np.arange(count), rng.permutation(count)):
        x = o.array(values[order])
        actual = segment_sum(o, x, o.array(ind[order], o.index), n)
        np.testing.assert_array_equal(o.numpy(actual), ref)


@pytest.mark.parametrize("task,n", [("R2", 13), ("A", 29), ("D", 29)])
def test_step_changes_input(ops, rng, task, n):
    # Compare every parameter and the value over distinct inputs. The first
    # step warms up, the second captures, and the third reuses the graph.
    o = ops
    cfg = Config.small(pivots=8)
    a = Trainer(o, task, 0, cfg)
    b = Trainer(o, task, 0, cfg)
    a.diagnose = True
    a.init_optimizer(record=True)
    b.init_optimizer()
    observations = []
    for seed in range(3):
        data = fixture(n, seed=seed, task=task)
        y = rng.normal(size=(n, 10 if task == "D" else 3)).astype("f")
        batch = a.batch(data)
        observations.append((batch, o.numpy(batch["modes"]).copy()))
        lr = 0.0001 * (seed + 1)
        va = a.update(batch, o.array(y), lr)
        vb = b.update(b.batch(data), o.array(y), lr)
        np.testing.assert_allclose(o.numpy(va), o.numpy(vb), rtol=2e-6, atol=2e-6)
        for k in a.w:
            np.testing.assert_allclose(o.numpy(a.w[k]), o.numpy(b.w[k]), rtol=2e-6, atol=2e-6)
            np.testing.assert_allclose(o.numpy(a.ema[k]), o.numpy(b.ema[k]), rtol=2e-6, atol=2e-6)
    if o.device == "cuda":
        assert a.records.replays == 2
        assert len(a.records.graphs) == 1
    for obs, original in observations:
        np.testing.assert_array_equal(o.numpy(obs["modes"]), original)


def test_span_inputs_and_screen(ops, rng):
    from omega.data import correlated_spans

    n = 72
    cfg = Config()
    obs = fixture(n)
    obs["feats"][:, 13] = 0
    obs["chords"] = np.empty((0, 2), "i")
    for start in (2, 25, 48):
        obs["feats"][start : start + 10, 13] = 1
    common = rng.normal(size=(64, 1, 4)).astype("f")
    for start in (2, 48):
        obs["M"][:, start : start + 10] = common
    original = obs["M"].copy()
    a = prepare(obs, "A", cfg)
    obs.update(seed=-1, X=np.full((n, 3), np.nan), contacts=[(11, 28)], segs=[(4, 70)])
    b = prepare(obs, "A", cfg)
    for k in ("paths", "probe", "modes", "parent_info", "feats"):
        np.testing.assert_array_equal(a[k], b[k])
    np.testing.assert_array_equal(original, obs["M"])
    assert b["paths"][7, 53] == 1
    extra, _ = correlated_spans(obs["feats"], a["modes"], {(4, 50)}, cfg.neighbors)
    assert (7, 53) not in extra


def test_varying_stream_state(ops, rng):
    # A cycle could use the previous graph's topology if the stable buffers
    # were only updated for real-valued fields. Vary the edge list as well.
    o = ops
    cfg = Config.small()
    a = Trainer(o, "R2", 1, cfg)
    b = Trainer(o, "R2", 1, cfg)
    a.init_optimizer(record=True)
    b.init_optimizer()
    for seed, order in enumerate(
        (list(range(12)), list(range(11, -1, -1)), [0, 2, 4, 6, 8, 10, 1, 3, 5, 7, 9, 11])
    ):
        obs = fixture(12, seed=seed, task="R2")
        obs["chords"] = np.array(list(zip(order, order[1:])), "i")
        y = o.array(rng.normal(size=(12, 3)).astype("f"))
        first = a.update(a.batch(obs), y, 0.0002)
        second = b.update(b.batch(obs), y, 0.0002)
        np.testing.assert_allclose(o.numpy(first), o.numpy(second), rtol=3e-6, atol=2e-6)
        for k in a.w:
            np.testing.assert_allclose(o.numpy(a.w[k]), o.numpy(b.w[k]), rtol=2e-6, atol=2e-6)


def test_validation_controls_restore_state(ops, rng):
    from omega.benchmark import evaluate, interventions

    o = ops
    cfg = Config.small()
    tr = Trainer(o, "R1", 1, cfg)
    cases = [
        fixture(n, seed=n, task="R1") | {"N": n, "X": rng.normal(size=(n, 3)).astype("f")}
        for n in (13, 24)
    ]
    probes = interventions(tr, cases)
    assert tr.cfg == cfg
    if o.is_torch:
        assert tr.model.cfg == cfg
    assert set(probes) == {
        "full",
        "omit_transport",
        "omit_condensation",
        "omit_chirality",
        "omit_preconditioner",
    }
    repeated = evaluate(tr, cases)
    for r, s in zip(probes["full"], repeated, strict=True):
        assert r["rmsd"] == s["rmsd"]
        assert r["hits"] == s["hits"]
