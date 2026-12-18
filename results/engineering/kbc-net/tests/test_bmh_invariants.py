"""BMH-Net invariant tests (run before any BMH training). Measured values: results/bmh_invariants.json.

1. Minkowski light-cone identity            5. GPU proximity hash: recall, no NumPy in forward
2. Woodbury dual inverse                    6. SE(3) equivariance (R^3 stage) and Cayley-Menger exactness
3. Bose-Einstein commutation + contact SNR  7. finite, non-zero gradients of every BMH-Net parameter
4. random-feature field: analytic force against finite differences, error against the exact kernel

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import mlx.core as mx
import numpy as np
import pytest
from scipy.linalg import expm

from benchmarks import data as D
from bmh import criteria as Cr
from bmh import field as Fd
from bmh import lsh
from bmh.data import prepare, preprocess
from bmh.lightcone import half_sq_dist, normalise
from bmh.model import BMHNet, variant
from bmh.resolvent import (bose_filter, coupling_inputs, flatten_features, graph_edges, precision_features,
                           smooth_ensemble, unit_columns, woodbury_dual, BETAS, BOSE_TERMS, BOSE_C)
from bmh.spectral import anchors, nystrom_parts
from bmh.train import grad_report, predict
from gmt import guard
from gmt.associative_coupling import topk_exact

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "bmh_invariants.json"
SRC = ROOT / "src" / "bmh"


def record(key, value):
    res = json.loads(OUT.read_text()) if OUT.exists() else {}
    res[key] = value
    OUT.write_text(json.dumps(res, indent=1))


def walk(rng, N, step=1.5):
    d = rng.normal(size=(N, 3))
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    return np.cumsum(step * d, 0)


def random_rotation(rng):
    Q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    if np.linalg.det(Q) < 0:
        Q[:, 0] = -Q[:, 0]
    return Q


def val_set():
    return [e for e in D.load("val") if e["check"]["valid"]]


# --------------------------------------------------------------------------- 1. light cone
def test_1_lightcone_identity():
    rng = np.random.default_rng(0)
    rows = {}
    for D_ in (3, 16):
        X = mx.array((rng.normal(size=(512, D_)) * 5.0).astype(np.float32))
        Xn, _ = normalise(X[None])                                 # production path: centred, unit r_g
        Xn = Xn[0]
        H = half_sq_dist(Xn, Xn)
        dv = Xn[:, None, :] - Xn[None, :, :]
        ref = 0.5 * (dv * dv).sum(-1)
        err = float((mx.abs(H - ref).max() / ref.max()).item())
        X64 = np.array(Xn, np.float64)
        r2 = (X64 ** 2).sum(1, keepdims=True)
        Xi = np.concatenate([(1 + r2) / 2, (1 - r2) / 2, X64], 1)
        g = np.concatenate([[-1.0], np.ones(D_ + 1)])
        H64 = -(Xi * g) @ Xi.T
        ref64 = 0.5 * ((X64[:, None] - X64[None]) ** 2).sum(-1)
        rows[str(D_)] = dict(rel_error_gpu_f32=err, rel_error_f64=float(np.abs(H64 - ref64).max() / ref64.max()),
                             null_norm_max=float(np.abs(((Xi * g) * Xi).sum(1)).max()))
    worst = max(r["rel_error_gpu_f32"] for r in rows.values())
    record("1_lightcone", dict(N=512, by_dim=rows, worst=worst, threshold=Cr.LIGHTCONE_TOL))
    assert worst < Cr.LIGHTCONE_TOL


def test_1b_supporting_nystrom_exact():
    """Supporting check (not a gate): the landmark Nystrom factor reproduces Euclidean distances."""
    rng = np.random.default_rng(3)
    X = rng.normal(size=(200, 3)) * 4.0
    anc = anchors(200, 32)
    A = np.array(anc)
    d = mx.array(np.linalg.norm(X[A][:, None] - X[None], axis=-1).astype(np.float32))
    Knm, W = nystrom_parts(d, anc, normalise=False)
    G = np.array(Knm @ W @ Knm.T, np.float64)
    g = np.diag(G)
    Dp = np.sqrt(np.maximum(g[:, None] + g[None] - 2 * G, 0.0))
    Dt = D.dmat(X)
    err = float(np.linalg.norm(Dp - Dt) / np.linalg.norm(Dt))
    record("1b_nystrom_supporting", dict(N=200, landmarks=32, rel_dist_error=err))
    assert err < 1e-2


# --------------------------------------------------------------------------- 2. Woodbury
def test_2_woodbury_dual_inverse():
    rng = np.random.default_rng(1)
    Ks, N, lam_rel = 64, 256, 0.1
    F = rng.normal(size=(Ks, N)).astype(np.float32) / np.sqrt(Ks)
    Om, _, lam = woodbury_dual(mx.array(F)[None], lam_rel)
    rhs = np.array(mx.array(F).T @ Om[0], np.float64)
    lam = float(lam.item())
    F64 = F.astype(np.float64)
    lhs = np.linalg.solve(F64.T @ F64 + lam * np.eye(N), F64.T)
    err = float(np.linalg.norm(lhs - rhs) / np.linalg.norm(lhs))
    # the same identity on a locked validation structure (K_s = 256 per temperature, float32 GPU)
    ex = [e for e in val_set() if e["N"] == 256][0]
    G = graph_edges(256, mx.array(ex["chords"].astype(np.int32)))
    Fv = flatten_features(smooth_ensemble(G, mx.array(ex["M"])))
    Omv, _, lamv = woodbury_dual(Fv)
    errs = []
    for t in range(Fv.shape[0]):
        f = np.array(Fv[t], np.float64)
        l = float(lamv[t].item())
        lh = np.linalg.solve(f.T @ f + l * np.eye(256), f.T)
        rh = np.array(Fv[t].T @ Omv[t], np.float64)
        errs.append(float(np.linalg.norm(lh - rh) / np.linalg.norm(lh)))
    record("2_woodbury", dict(N=N, K_s=Ks, lambda_rel=lam_rel, rel_error=err, threshold=Cr.WOODBURY_TOL,
                              validation_N256_Ks256_rel_error=errs))
    assert err < Cr.WOODBURY_TOL


# --------------------------------------------------------------------------- 3. Bose-Einstein + SNR
def contact_truth(ex):
    N = ex["N"]
    T = np.zeros((N, N), bool)
    for a, b in ex["contacts"]:
        (sa, ea), (sb, eb) = ex["segs"][a], ex["segs"][b]
        T[sa:ea, sb:eb] = T[sb:eb, sa:ea] = True
    return T


def background(ex, window=4):
    """Pairs that are neither contacts, nor near the chain, nor inside a chord-paired segment block."""
    N = ex["N"]
    idx = np.arange(N)
    B = np.abs(idx[:, None] - idx[None]) > window
    for i, j in ex["chords"]:
        B[max(0, i - 16):i + 17, max(0, j - 16):j + 17] = False
        B[max(0, j - 16):j + 17, max(0, i - 16):i + 17] = False
    return B & ~contact_truth(ex)


def snr(S, ex):
    T, Bg = contact_truth(ex), background(ex)
    return float((S[T].mean() - S[Bg].mean()) / (S[Bg].std() + 1e-12))


def seg_snr(S, ex):
    """Segment-pair SNR: block means of S over segment pairs (a, b), b >= a + 2, not chord-paired;
    (mean over realised contact blocks - mean over the other blocks) / std over the other blocks."""
    segs = ex["segs"]
    seg_of = -np.ones(ex["N"], int)
    for s_, (a, b) in enumerate(segs):
        seg_of[a:b] = s_
    paired = {frozenset((seg_of[i], seg_of[j])) for i, j in ex["chords"]}
    cont = {frozenset(p) for p in ex["contacts"]}
    on, off = [], []
    for a in range(len(segs)):
        for b in range(a + 2, len(segs)):
            key = frozenset((a, b))
            if key in paired:
                continue
            v = S[segs[a][0]:segs[a][1], segs[b][0]:segs[b][1]].mean()
            (on if key in cont else off).append(v)
    return float((np.mean(on) - np.mean(off)) / (np.std(off) + 1e-12))


def edge_scores(idx, valid, ex):
    """Edge precision (edges inside a realised contact block) and contact-pair recall."""
    T = contact_truth(ex)
    N = ex["N"]
    i = np.repeat(np.arange(N), idx.shape[1])
    j = idx.reshape(-1)
    v = valid.reshape(-1)
    hit = T[i[v], j[v]]
    rec = []
    for a, b in ex["contacts"]:
        (sa, ea), (sb, eb) = ex["segs"][a], ex["segs"][b]
        blk = ((i[v] >= sa) & (i[v] < ea) & (j[v] >= sb) & (j[v] < eb)) | \
              ((i[v] >= sb) & (i[v] < eb) & (j[v] >= sa) & (j[v] < ea))
        rec.append(bool(blk.any()))
    return float(hit.mean()) if hit.size else 0.0, float(np.mean(rec))


def test_3_bose_commutation_and_contact_snr():
    vs = val_set()
    ex = [e for e in vs if e["N"] == 256][0]
    N = 256
    G = graph_edges(N, mx.array(ex["chords"].astype(np.int32)))
    X = mx.array(ex["M"]).transpose(1, 0, 2).reshape(N, -1)          # (N, S c): M along the vertex axis
    Xt = bose_filter(G, X)                                           # (B, N, C) = P_beta M
    P = bose_filter(G, mx.eye(N))                                    # (B, N, N): the operator itself
    errs = []
    for b in range(len(BETAS)):
        lhs = Xt[b] @ Xt[b].T                                        # M~ M~^T (vertex Gram)
        rhs = P[b] @ (X @ X.T) @ P[b].T
        errs.append(float((mx.sqrt(((lhs - rhs) ** 2).sum()) / mx.sqrt((rhs ** 2).sum())).item()))
    # Chebyshev operator against the exact matrix exponential (float64)
    src, dst, w = (np.array(G[k]) for k in ("src", "dst", "w"))
    A = np.zeros((N, N))
    A[dst, src] = w
    L = np.eye(N) - A
    cheb_err = []
    for b, beta in enumerate(BETAS):
        Pex = sum(expm(-k * beta * L) for k in range(1, BOSE_TERMS + 1)) / BOSE_TERMS
        cheb_err.append(float(np.linalg.norm(np.array(P[b], np.float64) - Pex) / np.linalg.norm(Pex)))
    # (b) contact SNR and E_corr precision / recall on the locked validation set
    rows = []
    for e in vs:
        Mn = e["M"]
        S_, Nn, c = Mn.shape
        Mf = Mn.transpose(0, 2, 1).reshape(S_ * c, Nn).astype(np.float64)
        Mu = Mf / np.linalg.norm(Mf, axis=0, keepdims=True)
        raw = Mu.T @ Mu
        Gx = graph_edges(Nn, mx.array(e["chords"].astype(np.int32)))
        F = flatten_features(smooth_ensemble(Gx, mx.array(Mn)))
        Fu = np.array(unit_columns(F), np.float64)
        smooth = np.mean([f.T @ f for f in Fu], 0)
        q, _ = precision_features(F)
        qn = np.array(q, np.float64)
        prec = np.mean([f.T @ f for f in qn], 0)
        ci, _ = topk_exact(Mn, 4, 4)
        ci6, _ = topk_exact(Mn, 6, 4)
        cb = coupling_inputs(mx.array(Mn), mx.array(e["chords"].astype(np.int32)))
        pb, rb = edge_scores(np.array(cb["idx"]), np.array(cb["valid"]), e)
        p1, r1 = edge_scores(ci, np.ones_like(ci, bool), e)
        p6, r6 = edge_scores(ci6, np.ones_like(ci6, bool), e)
        rows.append(dict(N=Nn, snr_raw=snr(raw, e), snr_bose=snr(smooth, e), snr_bose_woodbury=snr(prec, e),
                         seg_snr_raw=seg_snr(raw, e), seg_snr_bose=seg_snr(smooth, e),
                         seg_snr_bose_woodbury=seg_snr(prec, e),
                         prec_bmh=pb, rec_bmh=rb, prec_v1_k4=p1, rec_v1_k4=r1, prec_v1_k6=p6, rec_v1_k6=r6))
    summ = {k: float(np.mean([r[k] for r in rows])) for k in rows[0] if k != "N"}
    summ["snr_gain_bose"] = summ["snr_bose"] / summ["snr_raw"]
    summ["snr_gain_bose_woodbury"] = summ["snr_bose_woodbury"] / summ["snr_raw"]
    summ["seg_snr_gain_bose"] = summ["seg_snr_bose"] / summ["seg_snr_raw"]
    summ["seg_snr_gain_bose_woodbury"] = summ["seg_snr_bose_woodbury"] / summ["seg_snr_raw"]
    by_N = {str(n): {k: float(np.mean([r[k] for r in rows if r["N"] == n])) for k in rows[0] if k != "N"}
            for n in D.SIZES}
    record("3_bose_commutation", dict(N=N, betas=list(BETAS), rel_error=errs, worst=max(errs),
                                      threshold=Cr.COMMUTE_TOL, chebyshev_degree=int(BOSE_C.shape[1] - 1),
                                      chebyshev_vs_expm_rel_error=cheb_err))
    record("3b_contact_snr", dict(structures=len(rows), mean=summ, by_N=by_N,
                                  note="vertex-pair SNR = (mean score on realised contact blocks - mean on "
                                       "background) / std of background; background excludes |i - j| <= 4 and "
                                       "+-16 around chords. Segment-pair SNR uses block means over segment pairs "
                                       "b >= a + 2 that are not chord-paired. Edge precision: share of E_corr "
                                       "edges inside realised contact blocks; recall: share of realised contact "
                                       "pairs with at least one edge."))
    assert max(errs) < Cr.COMMUTE_TOL


# --------------------------------------------------------------------------- 4. random-feature field
def np_field(Y, q, D_):
    """Float64 reference of the production random-feature potential (same constants)."""
    Om = np.array(Fd.orf(D_), np.float64)
    R = Om.shape[1]
    phi = 0.0
    for m in range(Fd.M_T):
        th = Y @ Om[m].T
        C, S = np.cos(th), np.sin(th)
        phi = phi + Fd.W_FIT[m] * (C @ (C.T @ q) + S @ (S.T @ q)) / R
    return phi


def test_4_field_force_and_kernel_error():
    rng = np.random.default_rng(4)
    fd = {}
    for D_ in (3, 16):
        N = 48
        Y = rng.normal(size=(N, D_)) * 2.0
        q = rng.normal(size=(N, 2))
        _, gr = Fd.field_and_grad(mx.array(Y[None].astype(np.float32)), mx.array(q[None].astype(np.float32)))
        gr = np.array(gr[0], np.float64)                                  # (N, H, D)
        h = 1e-5
        num = np.zeros_like(gr)
        for i in range(N):
            for a in range(D_):
                Yp, Ym = Y.copy(), Y.copy()
                Yp[i, a] += h
                Ym[i, a] -= h
                # moving x_i moves evaluation point and source i; the self term psi(x_i).psi(x_i) q_i is
                # constant, so the difference quotient of phi_i is the force at x_i from the other sources
                num[i, :, a] = (np_field(Yp, q, D_)[i] - np_field(Ym, q, D_)[i]) / (2 * h)
        fd[str(D_)] = float(np.linalg.norm(gr - num) / np.linalg.norm(num))
    kern = {}
    for N in (512, 1024):
        X = walk(rng, N)
        Xm = mx.array(X[None].astype(np.float32))
        mu, A = Fd.principal_frame3(Xm)
        Y = (Xm - mu) @ A
        q = mx.array(rng.normal(size=(1, N, 4)).astype(np.float32))
        phi, gr = Fd.field_and_grad(Y, q)
        pe, ge = Fd.direct_field(Y, q)
        pg = Fd.direct_gsum_field(Y, q)
        kern[str(N)] = dict(
            rel_l2_phi_vs_exact_kernel=float(mx.sqrt(((phi - pe) ** 2).sum() / (pe ** 2).sum()).item()),
            rel_l2_grad_vs_exact_kernel=float(mx.sqrt(((gr - ge) ** 2).sum() / (ge ** 2).sum()).item()),
            rel_l2_phi_vs_gaussian_sum=float(mx.sqrt(((phi - pg) ** 2).sum() / (pg ** 2).sum()).item()),
            rel_l2_gaussian_sum_vs_exact=float(mx.sqrt(((pg - pe) ** 2).sum() / (pe ** 2).sum()).item()))
    worst = max(fd.values())
    record("4_field", dict(force_vs_central_difference=fd, worst=worst, threshold=Cr.FORCE_TOL,
                           gaussian_terms=Fd.M_T, weights=Fd.W_FIT.tolist(), exponents=Fd.T_FIT.tolist(),
                           fit_max_rel_error=Fd.FIT_ERROR, fit_spec=Cr.QUAD_FIT_TOL,
                           fit_meets_spec=bool(Fd.FIT_ERROR < Cr.QUAD_FIT_TOL), features_per_scale=Fd.N_FEAT,
                           kernel_error=kern))
    assert worst < Cr.FORCE_TOL


# --------------------------------------------------------------------------- 5. GPU hash recall, no NumPy
class CallCounter:
    """Counts calls into NumPy and host transfers (item / tolist / __array__) while active."""

    def __init__(self):
        self.numpy, self.host, self.names = 0, 0, set()

    def __call__(self, frame, event, arg):
        if event == "c_call":
            mod = getattr(arg, "__module__", None) or ""
            name = getattr(arg, "__name__", "")
            owner = type(getattr(arg, "__self__", None)).__module__ if hasattr(arg, "__self__") else ""
            if mod.startswith("numpy") or owner.startswith("numpy"):
                self.numpy += 1
                self.names.add(f"{mod}.{name}")
            if name in ("item", "tolist", "__array__") and owner.startswith("mlx"):
                self.host += 1
                self.names.add(f"mlx.{name}")
        elif event == "call":
            if frame.f_globals.get("__name__", "").startswith("numpy"):
                self.numpy += 1
                self.names.add(frame.f_globals["__name__"] + "." + frame.f_code.co_name)


def test_5_gpu_hash_recall_and_no_numpy():
    from gmt.octree_fmm import build_forest, morton_knn, principal_frame
    rng = np.random.default_rng(5)
    rec = {}
    for N in (1024, 4096):
        X = walk(rng, N)
        ex = lsh.exact_knn_np(X)
        Xm = mx.array(X[None].astype(np.float32))
        from bmh.field import principal_frame3
        mu, A = principal_frame3(Xm)
        nb, _ = lsh.knn((Xm - mu) @ A)
        r = lsh.recall(ex, np.array(nb[0]))
        nb0, _ = lsh.knn((Xm - mu) @ A, refine=0)
        r0 = lsh.recall(ex, np.array(nb0[0]))
        mu1, V, _ = principal_frame(X)
        Y = (X - mu1) @ V
        forest = build_forest(Y[None], 32, 0.5)
        v1 = morton_knn(X[None], Y[None], forest.order, 8, 16, exclude=4)
        rec[str(N)] = dict(bmh_gpu_hash=r, bmh_hash_only_no_refine=r0, gmt_v1_morton=lsh.recall(ex, v1[0]))
        X16 = np.concatenate([X, rng.normal(size=(N, 13)) * 0.5], 1)
        e16 = lsh.exact_knn_np(X16)
        nb16, _ = lsh.knn(mx.array(X16[None].astype(np.float32)))
        rec[str(N)]["bmh_gpu_hash_R16"] = lsh.recall(e16, np.array(nb16[0]))
    # forward pass of BMH-Full under the call counter
    ex = [e for e in val_set() if e["N"] == 128][0]
    mx.random.seed(0)
    model = BMHNet(variant("BMH-Full"))
    b = prepare(ex, model.cfg)
    o = model(b.inp)
    mx.eval(o["X"])
    cc = CallCounter()
    sys.setprofile(cc)
    try:
        o = model(b.inp)
    finally:
        sys.setprofile(None)
    mx.eval(o["X"], o["energy"])
    guard.finite(o["X"], o["energy"], what="BMH forward")
    src = "".join(p.read_text() for p in SRC.glob("*.py"))
    cpu_stream = src.count("mx.cpu") + src.count("stream=")
    worst = min(v["bmh_gpu_hash"] for v in rec.values())
    record("5_gpu_hash", dict(recall=rec, worst=worst, threshold=Cr.RECALL_MIN, numpy_calls_in_forward=cc.numpy,
                              host_transfers_in_forward=cc.host, names=sorted(cc.names),
                              cpu_stream_uses_in_source=cpu_stream, k=lsh.K_NN, probes=lsh.N_PROBES,
                              scan=lsh.W_SCAN))
    assert cc.numpy == 0 and cc.host == 0 and cpu_stream == 0
    assert worst >= Cr.RECALL_MIN


# --------------------------------------------------------------------------- 6. SE(3) + Cayley-Menger
def test_6_se3_equivariance_and_cayley_menger():
    rng = np.random.default_rng(6)
    mx.random.seed(6)
    N, K = 192, 4
    model = BMHNet(variant("BMH-Full", K=K))
    feats = rng.normal(size=(N, D.N_IN)).astype(np.float32)
    Mn = rng.normal(size=(64, N, 4)).astype(np.float32)
    chords = np.array([(20 + p, 80 - p) for p in range(10)])
    inp, _ = preprocess(feats, Mn, chords, model.cfg)
    h, g, _ = model.init_state(inp)
    X = np.stack([walk(rng, N) for _ in range(K)])
    Rm = random_rotation(rng)
    t = rng.normal(size=3) * 5.0
    out = []
    for Xin in (X, X @ Rm.T + t):
        res = model.run_blocks(h, g, mx.array(Xin.astype(np.float32)), inp, start=6)
        guard.finite(res[2], what="frame-stage output")
        out.append(np.array(res[2], np.float64))
    want = out[0] @ Rm.T + t
    ref = out[0] - out[0].mean(1, keepdims=True)
    err = float(np.linalg.norm(out[1] - want) / np.linalg.norm(ref))
    moved = float(np.linalg.norm(out[0] - X) / np.linalg.norm(X - X.mean(1, keepdims=True)))
    # Cayley-Menger / Schoenberg: the R^3 output at N = 128
    ex = [e for e in val_set() if e["N"] == 128][0]
    b = prepare(ex, model.cfg)
    Xp, _ = predict(model, b)
    Dg = D.dmat(Xp)
    s = np.linalg.svd(Dg ** 2, compute_uv=False)
    ratio = float(s[5] / s[0])
    rhs = Dg[:, :, None] + Dg[None, :, :]                                      # T[i, k, j] = d_ik + d_kj
    lhs = Dg[:, None, :]                                                       # d_ij broadcast over k
    viol = int((lhs > rhs + 1e-12 * Dg.max()).sum())
    triples = Dg.shape[0] ** 3
    record("6_se3_cayley_menger", dict(N=N, K=K, rel_error=err, relative_displacement_by_blocks=moved,
                                       blocks="6-7 (R^3 frame stage)", threshold=Cr.EQUIV_TOL,
                                       sigma6_over_sigma1=ratio, sigma=s[:8].tolist(), cm_threshold=Cr.CM_TOL,
                                       triangle_violations=viol, triples=triples))
    assert moved > 1e-3
    assert err < Cr.EQUIV_TOL and ratio < Cr.CM_TOL and viol == 0 and triples >= Cr.TRIPLES_MIN


# --------------------------------------------------------------------------- 7. gradients
@pytest.mark.parametrize("name", ["BMH-Full", "BMH-NoSpectralInit", "BMH-3DOnly"])
def test_7_finite_nonzero_gradients(name):
    ex = [e for e in D.load("train") if e["check"]["valid"] and e["N"] == 128][0]
    mx.random.seed(0)
    model = BMHNet(variant(name))
    b = prepare(ex, model.cfg)
    loss, rows = grad_report(model, b)
    bad = [k for k, ok, mag in rows if not ok or mag == 0.0]
    groups = {k: [r for r in rows if r[0].startswith(k)] for k in ("funnel", "spec_scale", "z_raw", "z_prec", "size")}
    record(f"7_gradients_{name}", dict(loss=loss, parameters=len(rows), bad=bad,
                                      checked_groups={k: len(v) for k, v in groups.items()}))
    assert np.isfinite(loss) and not bad, bad
