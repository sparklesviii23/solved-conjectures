"""End-to-end smoke tests: every variant runs, chunked inference equals batched inference, the
generator is ambiguous by construction, and the SE(3) exponential is a rotation.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
import mlx.core as mx
import numpy as np
import pytest

from baselines.dense_pair_tensor import DenseConfig, DensePairTensor, classical_mds
from benchmarks import data as D
from benchmarks.train import metrics, predict, prepare
from gmt import annealing as an
from gmt import guard
from gmt.model import GMTNet, variant


@pytest.fixture(scope="module")
def pair():
    return D.make_example(64, 4545)


@pytest.mark.parametrize("name", ["GMT-Full", "GMT-3DOnly", "GMT-NoEnsemble", "GMT-NoMultipole", "GMT-SingleFiber"])
def test_variant_forward(pair, name):
    mx.random.seed(0)
    model = GMTNet(variant(name))
    b = prepare(pair[0], use_ensemble=model.cfg.use_ensemble)
    Xp, extra = predict(model, b)
    assert Xp.shape == (64, 3)
    assert extra["all"].shape[0] == model.cfg.K
    m = metrics(Xp, b)
    assert all(np.isfinite(v) for v in m.values())


def test_dense_lean_equals_plain(pair):
    mx.random.seed(0)
    model = DensePairTensor(DenseConfig(c_z=32, L=2, chunk=16))
    b = prepare(pair[0])
    d0 = model(b.feats, b.M, b.adj)
    d1 = model(b.feats, b.M, b.adj, lean=True)
    guard.finite(d0, d1)
    assert float(mx.abs(d0 - d1).max()) < 1e-4 * float(mx.abs(d0).max())


def test_fiber_chunk_equals_batched(pair):
    mx.random.seed(0)
    model = GMTNet(variant("GMT-Full", K=4))
    b = prepare(pair[1])
    a = model(b.feats, b.M, b.se)["X"]
    model.set_fiber_chunk(1)
    c = model(b.feats, b.M, b.se)["X"]
    model.set_fiber_chunk(None)
    assert float(mx.abs(a - c).max()) < 1e-4 * float(mx.abs(a).max())


def test_generator_is_ambiguous(pair):
    e0, e1 = pair
    assert np.array_equal(e0["chords"], e1["chords"])
    assert np.array_equal(e0["feats"], e1["feats"])
    assert not np.array_equal(e0["M"], e1["M"])
    assert set(map(tuple, e0["contacts"])).isdisjoint(set(map(tuple, e1["contacts"])))
    assert D.kabsch_rmsd(e0["X"], e1["X"]) > 1.0
    for e in pair:
        assert e["check"]["valid"]
        assert D.overlap_rate(D.dmat(e["X"])) == 0.0


def test_se3_exp_is_rotation():
    rng = np.random.default_rng(0)
    w = mx.array(rng.normal(size=(50, 3)).astype(np.float32))
    u = mx.array(rng.normal(size=(50, 3)).astype(np.float32))
    Rm, _ = an.se3_exp(w, u)
    Rn = np.array(Rm, np.float64)
    assert np.abs(Rn @ Rn.transpose(0, 2, 1) - np.eye(3)).max() < 1e-5
    assert np.abs(np.linalg.det(Rn) - 1).max() < 1e-5
    R0, _ = an.se3_exp(mx.zeros((1, 3)), u[:1])
    assert float(mx.abs(R0 - mx.eye(3)).max()) < 1e-7


def test_mds_recovers_euclidean():
    rng = np.random.default_rng(0)
    X = rng.normal(size=(40, 3)) * 5
    Y = classical_mds(D.dmat(X))
    assert D.kabsch_rmsd(Y, X) < 1e-8
