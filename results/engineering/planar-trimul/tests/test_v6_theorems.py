"""v6 tests: exactness limits, identities and pathology verdicts for Theorems 1-5.

Pathology tests assert the measured verdict, including the negative ones (Theorem 1 on P1 does not
beat flat rank-12 SVD; the exponential sum misses 1e-3 at P <= 4), so a change in behaviour fails.
"""
import math

import numpy as np
import pytest
import torch

from planar_trimul import stress_bench as sb
from planar_trimul.fock_h2 import (compress_state, exp_sum_fit, fock_dim, fock_features, fock_h2, gate_entries,
                                   gram_power_counterexample, sigmoid_cheb)
from planar_trimul.hankel_balance import contract, contract_hankel, dc_cross_factors, dc_peel, fp16_chain
from planar_trimul.recycle_defect import RecycleRunner, SigmaDeltaPlan
from planar_trimul.v6_blockops import (block_energy, far_residual_energy, h2_emulate, project_far, rel,
                                       svd_truncate)
from planar_trimul.wormhole_h2 import EvolvingPlan, constant, select_wormholes

torch.set_num_threads(4)


def _dense(l, A, B):
    return A @ B.transpose(-1, -2)


# ============================================================================== shared emulation
def test_h2_emulate_exact_at_full_rank():
    g = torch.Generator().manual_seed(0)
    A, B = torch.randn(3, 128, 128, generator=g), torch.randn(3, 128, 128, generator=g)
    far = np.ones((4, 4), bool)
    np.fill_diagonal(far, False)
    assert rel(h2_emulate(A, B, far, 32, 32), A @ B.transpose(-1, -2)) < 1e-6
    # r < b with identical bases per channel group: G = 1 and G = C differ but both stay finite
    for G in (1, 3):
        assert torch.isfinite(h2_emulate(A, B, far, 32, 8, G)).all()


# ============================================================================== Theorem 1
def test_t1_fock_kernel_identity():
    g = torch.Generator().manual_seed(1)
    U = torch.randn(20, 4, generator=g, dtype=torch.float64)
    W = torch.randn(20, 4, generator=g, dtype=torch.float64)
    for m in (1, 2, 3):
        F, H = fock_features(U, m), fock_features(W, m)
        assert F.shape[1] == fock_dim(4, m) == math.comb(4 + m, m)
        assert torch.allclose(F @ H.T, (1 + U @ W.T) ** m, rtol=1e-10, atol=1e-10)


def test_t1_gram_power_is_not_the_k_contraction():
    out = gram_power_counterexample(N=64, r=4, m=2)
    assert out["gram_diff"] < 1e-12 and out["moment_diff"] > 0.1


@pytest.mark.parametrize("fit", ["project", "skeleton"])
def test_t1_exact_limit(fit):
    N, c_z, C = 48, 6, 4
    g = torch.Generator().manual_seed(2)
    Z = torch.randn(N, N, c_z, generator=g)
    W = sb.BlockWeights.random(c_z, C, g, 2.0)
    A, B = gate_entries(Z, W)
    st = compress_state(Z, N)  # full fundamental rank
    res = fock_h2(st, W, m=1, fit=fit, A=A, B=B, oversample=100.0)
    Y = A @ B.transpose(-1, -2)
    assert torch.isfinite(res.Y).all()
    assert rel(res.Y, Y) < 1e-5


def test_t1_pathology_verdict_fail_documented():
    """P1: Fock-H^2 at stored rank r_Z = 6 (m = 2, D = 28) does NOT beat flat rank-12 SVD."""
    p = sb.p1_bosonic(256)
    Y = p.A @ p.B.transpose(-1, -2)
    flat12 = rel(svd_truncate(p.A, 12) @ svd_truncate(p.B, 12).transpose(-1, -2), Y)
    fock = fock_h2(compress_state(p.Z, 6), p.W, m=2, fit="project", A=p.A, B=p.B)
    assert torch.isfinite(fock.Y).all()
    assert rel(fock.Y, Y) > flat12


def test_t1_surrogate_accuracy_verdict():
    """Exponential sums for t^-1/2 on [0.05, 50] with P = 3 miss 1e-3 (Braess-Hackbusch norm); Chebyshev
    sigmoid errors on [-6, 6] are reported exactly."""
    es = exp_sum_fit(3, maxiter=40)
    t = np.exp(np.linspace(np.log(0.05), np.log(50), 5000))
    assert abs(np.abs(np.sqrt(t) * es(t) - 1).max() - es.max_rel) < 0.02
    assert es.max_abs_scaled > 1e-3
    assert sigmoid_cheb(5).max_abs < sigmoid_cheb(3).max_abs < 0.1


# ============================================================================== Theorem 2
def test_t2_dc_peel_exact():
    g = torch.Generator().manual_seed(3)
    A = torch.randn(2, 64, 64, generator=g, dtype=torch.float64) + 100.0
    B = torch.randn(2, 64, 64, generator=g, dtype=torch.float64) - 50.0 + torch.randn(2, 64, 1, generator=g,
                                                                                    dtype=torch.float64)
    PA, QA, Ar = dc_peel(A)
    PB, QB, Br = dc_peel(B)
    assert torch.allclose(PA @ QA.transpose(-1, -2) + Ar, A, atol=1e-10)
    assert Ar.mean(-1).abs().max() < 1e-12 and Ar.mean(-2).abs().max() < 1e-12
    L, R = dc_cross_factors(PA, QA, PB, QB, Ar, Br)
    Y = L @ R.transpose(-1, -2) + Ar @ Br.transpose(-1, -2)
    assert rel(Y, A @ B.transpose(-1, -2)) < 1e-13


def test_t2_exact_limit():
    g = torch.Generator().manual_seed(4)
    A, B = torch.randn(2, 64, 64, generator=g), torch.randn(2, 64, 64, generator=g)
    Y = A @ B.transpose(-1, -2)
    assert rel(contract(A, B, 64, "hankel", peel=True, oversample=0, power=0), Y) < 1e-5
    # rank-deficient product: exact at r = rank(Y) with a small sketch
    L = torch.randn(2, 64, 8, generator=g)
    A2, B2 = L @ torch.randn(2, 8, 64, generator=g), torch.randn(2, 64, 64, generator=g)
    Y2 = A2 @ B2.transpose(-1, -2)
    assert rel(contract_hankel(A2, B2, 8, oversample=4, power=0), Y2) < 1e-5


def test_t2_pathology_p2():
    p = sb.p2_cancellation(256, C=2)
    A, B = p.A.double(), p.B.double()
    Y = A @ B.transpose(-1, -2)
    Yr = p.A_ring.double() @ p.B_ring.double().transpose(-1, -2)
    err = {m: float((contract(A, B, 12, m, True) - Y).norm() / Yr.norm())
           for m in ("self_gramian", "hankel", "optimal", "operand_svd")}
    assert err["hankel"] < 0.1 * err["self_gramian"]
    assert err["hankel"] < 0.1 * err["operand_svd"]
    assert err["hankel"] < 1.5 * err["optimal"] + 1e-3


def test_t2_fp16_chain_no_overflow():
    p = sb.p2_cancellation(256, C=2)
    ok_naive, _, _ = fp16_chain(p.A, p.B, depth=48, mode="naive")
    ok_peel, _, _ = fp16_chain(p.A, p.B, depth=48, mode="peel")
    assert not ok_naive
    assert ok_peel


# ============================================================================== Theorem 3
def test_t3_exact_limit():
    p = sb.p3_stack(256, b=32, C=4, depth=6, split=3)
    zd = sb.run_stack(p.z0, p.weights, _dense, p.mask, p.inject)
    plan = EvolvingPlan(p.far, 32, constant(32), split=3, budget=4)
    z = sb.run_stack(p.z0, p.weights, plan, p.mask, p.inject)
    assert torch.isfinite(z).all()
    assert rel(z, zd) < 1e-5


def test_t3_residual_score_matches_brute_force():
    g = torch.Generator().manual_seed(5)
    A, B = torch.randn(2, 128, 128, generator=g), torch.randn(2, 128, 128, generator=g)
    far = np.ones((4, 4), bool)
    np.fill_diagonal(far, False)
    _, aux = h2_emulate(A, B, far, 32, 8, return_aux=True)
    s = far_residual_energy(aux["Afar"], aux["Bfar"], aux["bases"], 4, 32)
    bs = aux["bases"]
    RA = aux["Afar"] - project_far(aux["Afar"], bs.UA, bs.V, 4, 32)
    RB = aux["Bfar"] - project_far(aux["Bfar"], bs.UB, bs.V, 4, 32)
    brute = (block_energy(RA, 4, 32) + block_energy(RB, 4, 32)).sum(0)
    assert torch.allclose(s, brute, rtol=1e-3, atol=1e-3)
    new, pairs = select_wormholes(s, torch.from_numpy(far), 2)
    assert int(new.sum()) == int(far.sum()) - 4 and len(pairs) == 2


def test_t3_pathology_p3():
    p = sb.p3_stack(512, b=32, C=8)
    _, recs = sb.run_stack(p.z0, p.weights, _dense, p.mask, p.inject, collect=True)
    M = p.far.shape[0]
    static, worm = EvolvingPlan(p.far, 32, constant(12)), EvolvingPlan(p.far, 32, constant(12), split=24, budget=M)
    e_s = [rel(static(l, r["a"], r["b"]), r["a"] @ r["b"].transpose(-1, -2)) for l, r in enumerate(recs)]
    e_w = [rel(worm(l, r["a"], r["b"]), r["a"] @ r["b"].transpose(-1, -2)) for l, r in enumerate(recs)]
    assert np.mean(e_s[24:]) > 2.0 * np.mean(e_s[:24])  # the pathology is present
    assert np.mean(e_w[24:]) < 0.25 * np.mean(e_s[24:])  # wormholes remove most of it
    found = {tuple(x) for x in worm.log["pairs"].tolist()} & {tuple(x) for x in p.spike_pairs.tolist()}
    assert len(found) == len(p.spike_pairs)


# ============================================================================== Theorem 4
mx = pytest.importorskip("mlx.core")


def _fb():
    from planar_trimul import fermion_boson_attn as fb
    return fb


def test_t4_exact_limit_starting_and_ending():
    fb = _fb()
    src = sb.P4(64)
    q, k, v = src.rows(0, 64)
    ex = fb.Explicit(q, k, v, src.bias)
    Od, _ = fb.dense_attention(ex)
    O, _, st = fb.fermion_boson_attention(ex, fb.FBConfig(all_keys=True))
    assert st["nonfinite"] == 0
    assert np.linalg.norm(O - Od) / np.linalg.norm(Od) < 1e-6
    # ending orientation: starting form on transposed data equals the direct ending formula
    en = ex.ending()
    Oe, _, _ = fb.fermion_boson_attention(en, fb.FBConfig(all_keys=True))
    Oe = np.transpose(Oe, (1, 0, 2))
    ref = np.array(fb.ending_reference(q, k, v, src.bias))
    assert np.linalg.norm(Oe - ref) / np.linalg.norm(ref) < 1e-6


def test_t4_pathology_p4():
    fb = _fb()
    src = sb.P4(256)
    Od, _ = fb.dense_attention(src)
    O, _, st = fb.fermion_boson_attention(src, fb.FBConfig())
    Of, _, _ = fb.fermion_boson_attention(src, fb.FBConfig(feature="none"))
    e, ef = (np.linalg.norm(x - Od) / np.linalg.norm(Od) for x in (O, Of))
    assert st["nonfinite"] == 0
    assert e < 0.02 and e < 0.1 * ef
    cert = fb.spread_certificates(src, np.arange(0, 256, 32))
    assert cert["iso_pass"] == 0.0 and cert["aniso_median"] < cert["iso_median"]


def test_t4_white_noise_falsifier_breaks():
    fb = _fb()
    src = sb.P4(256, white_noise=True)
    Od, _ = fb.dense_attention(src)
    O, _, _ = fb.fermion_boson_attention(src, fb.FBConfig())
    assert np.linalg.norm(O - Od) / np.linalg.norm(Od) > 0.1


# ============================================================================== Theorem 5
def test_t5_bilinear_identity():
    g = torch.Generator().manual_seed(6)
    A0, B0, A1, B1 = (torch.randn(2, 32, 32, generator=g, dtype=torch.float64) for _ in range(4))
    lhs = A1 @ B1.transpose(-1, -2)
    rhs = A0 @ B0.transpose(-1, -2) + (A1 - A0) @ B0.transpose(-1, -2) + A1 @ (B1 - B0).transpose(-1, -2)
    assert torch.allclose(lhs, rhs, atol=1e-12)


def test_t5_exact_limit():
    p5 = sb.p5_recycle(128, b=32, C=4, depth=4, n_recycle=3)
    zd = RecycleRunner(p5, "dense").run()
    for method in ("h2", "derivative"):
        z = RecycleRunner(p5, method, r=32, anchor="h2").run()
        assert all(torch.isfinite(x).all() for x in z)
        assert max(rel(a, b) for a, b in zip(z, zd)) < 1e-5
    sd = SigmaDeltaPlan(p5.base.far, 32, 32)
    z = sb.run_stack(p5.base.z0, p5.base.weights, sd, p5.base.mask)
    assert rel(z, sb.run_stack(p5.base.z0, p5.base.weights, _dense, p5.base.mask)) < 1e-5


def test_t5_pathology_p5_small_gain():
    """Measured verdict: the derivative scheme (dense anchor) lowers the final-recycle error on P5 at r = 4,
    but the error does not decay with ||dZ|| (see RESULTS_V6.md)."""
    p5 = sb.p5_recycle(256, depth=24, n_recycle=6)
    zd = RecycleRunner(p5, "dense").run()
    eh = [rel(a, b) for a, b in zip(RecycleRunner(p5, "h2", r=4).run(), zd)]
    ed = [rel(a, b) for a, b in zip(RecycleRunner(p5, "derivative", r=4).run(), zd)]
    assert ed[-1] < eh[-1]
    assert ed[-1] > 0.2 * eh[-1]
