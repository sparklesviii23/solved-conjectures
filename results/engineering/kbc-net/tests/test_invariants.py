"""The five mandatory mathematical invariants of GMT-Net. Measured values go to results/invariants.json.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
import json
from pathlib import Path

import mlx.core as mx
import numpy as np
import pytest

from baselines.dense_pair_tensor import DenseConfig, DensePairTensor
from benchmarks import data as D
from benchmarks.train import grad_report, predict, prepare
from gmt import guard
from gmt.associative_coupling import dense_coupling, mtmv, topk_exact
from gmt.model import GMTNet, variant
from gmt.near_strip import static_edges
from gmt.octree_fmm import build_forest, direct_field, fmm_field, principal_frame

RES = Path(__file__).resolve().parents[1] / "results" / "invariants.json"
THETA = 0.5


def record(key, value):
    RES.parent.mkdir(exist_ok=True)
    d = json.loads(RES.read_text()) if RES.exists() else {}
    d[key] = value
    RES.write_text(json.dumps(d, indent=1))


def random_rotation(rng):
    Q, Rr = np.linalg.qr(rng.normal(size=(3, 3)))
    Q = Q * np.sign(np.diag(Rr))
    if np.linalg.det(Q) < 0:
        Q[:, 0] = -Q[:, 0]
    return Q


def walk(rng, N, step=1.5):
    d = rng.normal(size=(N, 3))
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    return np.cumsum(step * d, 0)


# --------------------------------------------------------------------------- 1. SE(3) equivariance
def test_1_se3_equivariance():
    rng = np.random.default_rng(1)
    mx.random.seed(1)
    N, K = 192, 4
    model = GMTNet(variant("GMT-Full", K=K))
    feats = mx.array(rng.normal(size=(N, D.N_IN)).astype(np.float32))
    Mn = rng.normal(size=(64, N, 4)).astype(np.float32)
    ci, cv = topk_exact(Mn, 4, 4)
    chords = np.array([(20 + p, 80 - p) for p in range(10)])
    se = static_edges(N, 4, chords, ci, cv)
    h, g, _ = model.init_state(feats)
    X = np.stack([walk(rng, N) for _ in range(K)])
    Rm = random_rotation(rng)
    t = rng.normal(size=3) * 5.0
    out = []
    for Xin in (X, X @ Rm.T + t):
        res = model.run_blocks(h, g, mx.array(Xin.astype(np.float32)), mx.array(Mn), se, start=6)
        guard.finite(res[2], what="frame-stage output")
        out.append(np.array(res[2], np.float64))
    want = out[0] @ Rm.T + t
    ref = out[0] - out[0].mean(1, keepdims=True)
    err = float(np.linalg.norm(out[1] - want) / np.linalg.norm(ref))
    moved = float(np.linalg.norm(out[0] - X) / np.linalg.norm(X - X.mean(1, keepdims=True)))
    record("1_se3_equivariance", dict(N=N, K=K, rel_error=err, blocks="6-7 (R^3 frame stage)",
                                      relative_displacement_by_blocks=moved, threshold=1e-5))
    assert moved > 1e-3, "blocks 6-7 did not move the coordinates; the test would be vacuous"
    assert err < 1e-5


# --------------------------------------------------------------------------- 2. Cayley-Menger / Schoenberg
def test_2_cayley_menger_rank_and_triangles():
    mx.random.seed(2)
    ex = D.make_example(128, 4242)[0]
    b = prepare(ex)
    model = GMTNet(variant("GMT-Full"))
    Xp, _ = predict(model, b)
    Dg = D.dmat(Xp)
    s = np.linalg.svd(Dg ** 2, compute_uv=False)
    ratio = float(s[5] / s[0])
    # triangle inequality d_ij <= d_ik + d_kj over all triples (i, j, k); T[i, j, k] = d_ik + d_kj
    lhs = Dg[:, :, None]
    rhs = Dg[:, None, :] + Dg.T[None, :, :]
    tol = 1e-12 * Dg.max()
    viol = int((lhs > rhs + tol).sum())
    n_triples = Dg.shape[0] ** 3
    # contrast: the raw distance matrix of the (untrained) dense pair tensor
    dense = DensePairTensor(DenseConfig())
    _, extra = predict(dense, b)
    Dd = extra["D_raw"]
    sd = np.linalg.svd(Dd ** 2, compute_uv=False)
    rhs_d = Dd[:, None, :] + Dd.T[None, :, :]
    viol_d = int((Dd[:, :, None] > rhs_d + 1e-12 * Dd.max()).sum())
    record("2_cayley_menger", dict(N=128, sigma6_over_sigma1=ratio, sigma=s[:8].tolist(),
                                   triangle_violations=viol, triples=n_triples, threshold=1e-6,
                                   dense_raw_sigma6_over_sigma1=float(sd[5] / sd[0]),
                                   dense_raw_triangle_violation_rate=viol_d / n_triples))
    assert ratio < 1e-6
    assert viol == 0


# --------------------------------------------------------------------------- 3. associative coupling
def test_3_associative_coupling():
    rng = np.random.default_rng(3)
    N, S, c, r = 256, 64, 4, 16
    M = mx.array(rng.normal(size=(S, N, c)).astype(np.float32))
    V = mx.array(rng.normal(size=(N, r)).astype(np.float32))
    W = mx.array(rng.normal(size=(c, c)).astype(np.float32))
    fast = mtmv(M, V, W)
    J = dense_coupling(M)                                           # (N, N, c, c), J[i,j,d,c]
    Jw = mx.einsum("ijdc,dc->ij", J, W)
    ref = Jw @ V
    guard.finite(fast, ref, what="coupling")
    err = float(mx.sqrt(((fast - ref) ** 2).sum() / (ref ** 2).sum()).item())
    # float64 truth for both
    Mn, Vn, Wn = (np.array(a, np.float64) for a in (M, V, W))
    truth = np.einsum("ijdc,dc->ij", np.einsum("sid,sjc->ijdc", Mn, Mn) / S, Wn) @ Vn
    e_fast = float(np.linalg.norm(np.array(fast) - truth) / np.linalg.norm(truth))
    e_ref = float(np.linalg.norm(np.array(ref) - truth) / np.linalg.norm(truth))
    record("3_associative_coupling", dict(N=N, S=S, c_m=c, rel_error_fp32=err, fast_vs_fp64=e_fast,
                                          dense_vs_fp64=e_ref, threshold=1e-6))
    assert err < 1e-6


# --------------------------------------------------------------------------- 4. octree multipole parity
@pytest.mark.parametrize("N", [512, 1024])
@pytest.mark.parametrize("geometry", ["chain", "ball"])
def test_4_octree_parity(N, geometry):
    rng = np.random.default_rng(N + (0 if geometry == "chain" else 7))
    if geometry == "chain":
        X = walk(rng, N)
    else:
        u = rng.normal(size=(N, 3))
        u /= np.linalg.norm(u, axis=1, keepdims=True)
        X = u * (rng.uniform(size=(N, 1)) ** (1 / 3)) * 1.2 * N ** (1 / 3)
    mu, V, _ = principal_frame(X)
    Y = (X - mu) @ V
    q = mx.array(rng.normal(size=(1, N, 4)).astype(np.float32))
    Ym = mx.array(Y[None].astype(np.float32))
    f = build_forest(Y[None], 32, THETA)
    p, g = fmm_field(Ym, q, f)
    pe, ge = direct_field(Ym, q)
    guard.finite(p, g, pe, ge, what="multipole field")
    e_phi = float(mx.sqrt(((p - pe) ** 2).sum() / (pe ** 2).sum()).item())
    e_grad = float(mx.sqrt(((g - ge) ** 2).sum() / (ge ** 2).sum()).item())
    n_far = sum(len(t) for t, _ in f.far)
    direct_frac = len(f.near[0]) * f.ls ** 2 / N ** 2
    record(f"4_octree_parity_{geometry}_{N}", dict(N=N, theta=THETA, n_leaf=32, eps=1.0, p=2,
                                                    rel_l2_phi=e_phi, rel_l2_grad=e_grad, m2l_pairs=n_far,
                                                    direct_fraction_of_N2=direct_frac, threshold=2e-3))
    assert e_phi < 2e-3 and e_grad < 2e-3


# --------------------------------------------------------------------------- 5. finite gradients
@pytest.mark.parametrize("which", ["GMT-Full", "Dense"])
def test_5_finite_nonzero_gradients(which):
    mx.random.seed(5)
    ex = D.make_example(64, 4343)[1]
    b = prepare(ex)
    model = GMTNet(variant("GMT-Full")) if which == "GMT-Full" else DensePairTensor(DenseConfig())
    loss, rows = grad_report(model, b)
    bad = [k for k, fin, mag in rows if not fin]
    zero = [k for k, fin, mag in rows if mag == 0.0]
    record(f"5_gradients_{which}", dict(loss=loss, parameters=len(rows), non_finite=bad, zero=zero))
    assert np.isfinite(loss)
    assert not bad
    assert not zero
