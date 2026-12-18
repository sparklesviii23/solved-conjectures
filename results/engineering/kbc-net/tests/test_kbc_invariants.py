"""KBC-Net invariant tests (run before the locked benchmarks). Measured values: results/kbc_invariants.json.

1. full-rank exactness of the pair algebra      5. stress decrease, SE(3) equivariance, Cayley-Menger
2. exact residual on active edges               6. GPU-only forward pass
3. sample decomposition: SNR and time           7. finite, non-zero gradients of every parameter
4. Krein operator and spectral start

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

import mlx.core as mx
import numpy as np
import pytest

from benchmarks import data as D
from gmt import guard
from kbc import criteria as Cr
from kbc import krein as Kr
from kbc.data import prepare, sample_modes
from kbc.model import KBCNet, VARIANTS, variant
from kbc.pairs import build_support, edge_dot, factors, to_dense, transpose, triangle_product
from kbc.train import grad_report, predict

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(os.environ.get("KBC_INVARIANTS_OUT", ROOT / "results" / "kbc_invariants.json"))
SRC = ROOT / "src" / "kbc"


def finite_tree(v):
    if isinstance(v, dict):
        return all(finite_tree(x) for x in v.values())
    if isinstance(v, (list, tuple)):
        return all(finite_tree(x) for x in v)
    return not isinstance(v, float) or np.isfinite(v)


def record(key, value):
    assert finite_tree(value), f"non-finite measurement in {key}: {value}"
    res = json.loads(OUT.read_text()) if OUT.exists() else {}
    res[key] = value
    OUT.write_text(json.dumps(res, indent=1))


def val_set():
    return [e for e in D.load("val") if e["check"]["valid"]]


def f32(x):
    return mx.array(np.asarray(x, np.float32))


def rel(A, B):
    return float(np.linalg.norm(np.asarray(A, np.float64) - B) / np.linalg.norm(B))


def random_support(rng, N, K, p, density, Kt, pivots=None):
    adj = np.triu(rng.random((N, N)) < density, 1)
    adj |= adj.T
    nbr, valid = np.zeros((N, K), np.int32), np.zeros((N, K), bool)
    for i in range(N):
        j = np.nonzero(adj[i])[0][:K]
        nbr[i, :len(j)], valid[i, :len(j)] = j, True
    piv = np.arange(N)[:p] if pivots is None else pivots
    return build_support(mx.array(piv.astype(np.int32)), mx.array(nbr), mx.array(valid), Kt)


def on_support(Z, sup):
    """Values of a background-plus-edges state with every edge value taken from Z (N, N, C)."""
    p = np.array(sup.piv)
    nb, ok = np.array(sup.nbr), np.array(sup.valid)
    i = np.arange(len(nb))[:, None]
    return np.concatenate([Z[:, p], Z[p].transpose(1, 0, 2), Z[i, nb] * ok[..., None]], 1)


# --------------------------------------------------------------------------- 1
def test_1_full_rank_exactness():
    rng = np.random.default_rng(1)
    N, C = 32, 6
    sup = random_support(rng, N, N - 1, N, 1.1, N - 1)                  # p = N, every edge active
    A, B = rng.normal(size=(2, N, N, C))
    ha, hb = f32(on_support(A, sup)), f32(on_support(B, sup))
    eps, ref = 1e-4, 7
    errs = dict(cross=rel(to_dense(ha, sup, eps, ref), A))
    out = triangle_product(ha, hb, sup, eps, ref)
    errs["outgoing"] = rel(out, on_support(np.einsum("ikc,jkc->ijc", A, B), sup))
    inc = triangle_product(transpose(ha, sup), transpose(hb, sup), sup, eps, ref)
    errs["incoming"] = rel(inc, on_support(np.einsum("kic,kjc->ijc", A, B), sup))
    # sparse background split: random smooth part plus independent edge values, all four product terms active
    U, V = rng.normal(size=(2, N, 5, C))
    bg = np.einsum("irc,jrc->ijc", U, V)
    sp = random_support(rng, N, N - 1, N, 0.3, N - 1)
    nb, ok = np.array(sp.nbr), np.array(sp.valid)
    i = np.arange(N)[:, None]
    res = {}
    dense = []
    states = []
    for k in range(2):
        E = rng.normal(size=(N, N, C))
        S = np.zeros((N, N, C))
        for a in range(N):
            S[a, nb[a][ok[a]]] = E[a, nb[a][ok[a]]]
        Z = bg * (1 + k) + S
        h = np.concatenate([bg * (1 + k), bg.transpose(1, 0, 2) * (1 + k), Z[i, nb] * ok[..., None]], 1)
        dense.append((Z, S))
        states.append(f32(h))
    Y = np.array(triangle_product(*states, sp, eps, ref), np.float64)
    (ZA, SA), (ZB, SB) = dense
    full = np.einsum("ikc,jkc->ijc", ZA, ZB)
    fill = np.einsum("ikc,jkc->ijc", SA, SB)                            # sparse x sparse part
    want = np.concatenate([full - fill, (full - fill).transpose(1, 0, 2), full[i, nb] * ok[..., None]], 1)
    res["rank5_plus_sparse"] = rel(Y, want)
    errs.update(res)
    worst = max(errs.values())
    record("1_full_rank", dict(N=N, p=N, errors=errs, worst=worst, threshold=Cr.EXACT_TOL, ridge=eps, refinements=ref))
    assert worst < Cr.EXACT_TOL


# --------------------------------------------------------------------------- 2
def test_2_exact_residual_on_active_edges():
    rng = np.random.default_rng(2)
    worst, off = 0.0, {}
    for N, p in ((64, 24), (256, 24)):
        sup = random_support(rng, N, 32, p, 12.0 / N, 8, np.sort(rng.permutation(N)[:p]))
        C = 16
        U, V = rng.normal(size=(2, N, p, C)) / np.sqrt(p)
        bg = np.einsum("irc,jrc->ijc", U, V)
        nb, ok = np.array(sup.nbr), np.array(sup.valid)
        i = np.arange(N)[:, None]
        pv = np.array(sup.piv)
        S = rng.normal(size=(N, 32, C)) * ok[..., None]
        h = f32(np.concatenate([bg[:, pv], bg[pv].transpose(1, 0, 2), (bg[i, nb] + S) * ok[..., None]], 1))
        W1, W2 = (f32(rng.normal(size=(C, C)) / np.sqrt(C)) for _ in range(2))

        def phi(z):                                                     # LayerNorm + gated linear map
            z = mx.fast.layer_norm(z, None, None, 1e-5)
            return mx.sigmoid(z @ W1) * mx.tanh(z @ W2)
        want = phi(h)
        Ut, Vt, St = factors(want, sup, 1e-2)
        got = (St + edge_dot(Ut, Vt, sup)).transpose(1, 2, 0)
        v = sup.valid[..., None]
        worst = max(worst, float(mx.abs((got - want[:, 2 * p:]) * v).max().item()))
        full = np.array(phi(f32(bg)), np.float64)
        off[str(N)] = rel(np.array(Ut @ Vt.swapaxes(-1, -2)).transpose(1, 2, 0), full)
    record("2_residual", dict(max_abs_error=worst, threshold=Cr.RESIDUAL_TOL, p=24,
                              off_edge_relative_error_random_background=off))
    assert worst < Cr.RESIDUAL_TOL


# --------------------------------------------------------------------------- 3
def seg_snr(S, ex):
    """(mean over realised contact segment pairs - mean over the others) / std of the others."""
    segs = ex["segs"]
    seg_of = -np.ones(ex["N"], int)
    for s_, (a, b) in enumerate(segs):
        seg_of[a:b] = s_
    paired = {frozenset((seg_of[i], seg_of[j])) for i, j in ex["chords"]}
    cont = {frozenset(q) for q in ex["contacts"]}
    on, offv = [], []
    for a in range(len(segs)):
        for b in range(a + 2, len(segs)):
            key = frozenset((a, b))
            if key not in paired:
                (on if key in cont else offv).append(S[segs[a][0]:segs[a][1], segs[b][0]:segs[b][1]].mean())
    return float((np.mean(on) - np.mean(offv)) / (np.std(offv) + 1e-12))


def scores(F):
    X = F.transpose(0, 2, 1).reshape(len(F), -1)
    cov = X @ X.T
    n = np.linalg.norm(X, axis=1)
    return cov / np.outer(n, n), cov


def test_3_sample_modes_snr_and_time():
    r_model = variant("KBC-Full").r_s
    ranks = (8, 16, 24, 32, 64)
    tab = {str(r): dict(cosine=[], covariance=[]) for r in ranks}
    for e in val_set():
        M = mx.array(e["M"])
        for r in ranks:
            c, k = scores(np.array(sample_modes(M, r), np.float64))
            tab[str(r)]["cosine"].append(seg_snr(c, e))
            tab[str(r)]["covariance"].append(seg_snr(k, e))
    snr = {r: {k: float(np.mean(v)) for k, v in q.items()} for r, q in tab.items()}
    raw = snr["64"]["cosine"]
    keep = {r: {k: v / raw for k, v in q.items()} for r, q in snr.items()}
    N = Cr.N_MAX
    M = mx.random.normal((D.S_ENS, N, D.C_M))
    mx.eval(M)
    ts = []
    for _ in range(12):
        t0 = time.perf_counter()
        mx.eval(sample_modes(M, r_model))
        ts.append((time.perf_counter() - t0) * 1e3)
    ms = float(np.median(ts[2:]))
    kept = keep[str(r_model)]["covariance"]
    record("3_sample_modes", dict(r_s=r_model, snr=snr, kept_vs_raw_cosine=keep, raw_segment_snr=raw, kept=kept,
                                  threshold=Cr.SNR_KEEP_MIN, ms_at_N_max=ms, ms_threshold=Cr.SVD_MS_MAX, N=N))
    assert kept > Cr.SNR_KEEP_MIN
    assert ms < Cr.SVD_MS_MAX


# --------------------------------------------------------------------------- 4
def test_4_krein_operator_and_spectral_start():
    rng = np.random.default_rng(4)
    op_err, rmsd, cross = 0.0, {}, {}
    for N in (128, 512, 4096):
        X = np.cumsum(rng.normal(size=(N, 3)), 0)
        X = (X - X.mean(0)) / X.std()
        Up, Um = Kr.krein_lift(f32(X))
        if N <= 512:
            D2 = D.dmat(X) ** 2
            op_err = max(op_err, rel(Up @ Up.T - Um @ Um.T, D2))
        op = lambda v: Up @ (Up.T @ v) - Um @ (Um.T @ v)                # noqa: E731
        start = mx.array(rng.normal(size=(N, Kr.Q_SUB)).astype(np.float32))
        mx.reset_peak_memory()
        X3, w = Kr.schoenberg(op, start, floor_rel=1e-7)
        mx.eval(X3)
        peak = mx.get_peak_memory()
        rmsd[str(N)] = D.kabsch_rmsd(np.array(X3), X)
        # completion from p = 24 pivot columns only
        piv = np.sort(rng.permutation(N)[:24])
        C = f32(((X[:, None] - X[piv][None]) ** 2).sum(-1))
        W = Kr.symmetric_pinv(C[mx.array(piv)], 1e-3, 2)
        Xc, _ = Kr.schoenberg(Kr.distance_operator(C, W, None, None), C @ mx.array(rng.normal(size=(24, 12)).astype(np.float32)))
        cross[str(N)] = D.kabsch_rmsd(np.array(Xc), X)
    no_dense = peak < 4 * 4096 ** 2                                     # below one N x N float32 matrix
    worst = max(rmsd.values())
    record("4_krein", dict(operator_rel_error=op_err, threshold=Cr.KREIN_TOL, rmsd=rmsd, worst_rmsd=worst,
                           rmsd_threshold=Cr.SPECTRAL_RMSD_MAX, rmsd_from_24_pivot_columns=cross,
                           peak_bytes_N4096=int(peak), dense_matrix_bytes_N4096=4 * 4096 ** 2))
    assert op_err < Cr.KREIN_TOL and worst < Cr.SPECTRAL_RMSD_MAX and no_dense


# --------------------------------------------------------------------------- 5
def random_rotation(rng):
    Q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    if np.linalg.det(Q) < 0:
        Q[:, 0] = -Q[:, 0]
    return Q


def test_5_stress_equivariance_cayley_menger():
    rng = np.random.default_rng(5)
    N, p = 192, 24
    sup = random_support(rng, N, 32, p, 14.0 / N, 8, np.sort(rng.permutation(N)[:p]))
    d = rng.normal(size=(N, 3))
    X = np.cumsum(1.5 * d / np.linalg.norm(d, axis=1, keepdims=True), 0)
    Dx = D.dmat(X)
    noise = rng.normal(size=(N, N)) * 0.2
    Dn = np.abs(Dx * (1 + (noise + noise.T) / 2))
    w = rng.uniform(0.2, 2.0, size=(N, N))
    w = (w + w.T) / 2
    nb, ok, pv = np.array(sup.nbr), np.array(sup.valid), np.array(sup.piv)
    i = np.arange(N)[:, None]
    dE, wE = f32(Dn[i, nb] * ok), f32(w[i, nb] * ok)
    dP, wP = f32(Dn[:, pv]), f32(w[:, pv] * (np.arange(N)[:, None] != pv[None]))
    X0 = X + rng.normal(size=X.shape) * 3.0

    def run(Xin, steps):
        Y = f32(Xin)
        st = [float(Kr.stress(Y, sup, dE, wE, dP, wP).item())]
        Y = Kr.optimal_scale(Y - Y.mean(0, keepdims=True), sup, dE, wE, dP, wP)
        st.append(float(Kr.stress(Y, sup, dE, wE, dP, wP).item()))
        for _ in range(steps):
            Y = Kr.guttman_step(Y, sup, dE, wE, dP, wP)
            st.append(float(Kr.stress(Y, sup, dE, wE, dP, wP).item()))
        return Y, st
    _, st = run(X0, 30)
    drops = np.diff(st)
    R, t = random_rotation(rng), rng.normal(size=3) * 5.0

    def solve(Xin):
        Y, near = f32(Xin), None
        for k in range(6):
            near = Kr.near_pairs(Y, 1.15, 1.0) if k == 3 else near
            Y = Kr.guttman_step(Y, sup, dE, wE, dP, wP, near)
        return np.array(Kr.separate(Y, 1.15), np.float64)
    a, b = solve(X0), solve(X0 @ R.T + t)
    eq = float(np.linalg.norm(b - (a @ R.T + t)) / np.linalg.norm(a - a.mean(0)))
    # network output: Cayley-Menger rank and the triangle inequality
    mx.random.seed(5)
    ex = [e for e in val_set() if e["N"] == 256][0]
    model = KBCNet(variant("KBC-Full"))
    Xo, _ = predict(model, prepare(ex, model.cfg))
    s = np.linalg.svd(D.dmat(Xo) ** 2, compute_uv=False)
    Do = D.dmat(Xo)
    tri = rng.integers(0, len(Xo), size=(2 ** 21, 3))
    u, v, z = (Do[tri[:, k], tri[:, (k + 1) % 3]] for k in range(3))
    viol = int(((u > v + z + 1e-9) | (v > u + z + 1e-9) | (z > u + v + 1e-9)).sum())
    cm = float(s[5] / s[0])
    record("5_geometry", dict(stress=st, strictly_decreasing=bool((drops < 0).all()), largest_change=float(drops.max()),
                              equivariance=eq, equiv_threshold=Cr.EQUIV_TOL, sigma6_over_sigma1=cm,
                              cm_threshold=Cr.CM_TOL, triangle_violations=viol, triples=len(tri)))
    assert (drops < 0).all()
    assert eq < Cr.EQUIV_TOL and cm < Cr.CM_TOL and viol == 0 and len(tri) >= Cr.TRIPLES_MIN


# --------------------------------------------------------------------------- 6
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
        elif event == "call" and frame.f_globals.get("__name__", "").startswith("numpy"):
            self.numpy += 1
            self.names.add(frame.f_globals["__name__"] + "." + frame.f_code.co_name)


def test_6_gpu_only_forward():
    mx.random.seed(0)
    ex = [e for e in val_set() if e["N"] == 128][0]
    counts = {}
    for lean in (False, True):
        model = KBCNet(variant("KBC-Full"))
        b = prepare(ex, model.cfg)
        mx.eval(model(b.inp, lean=lean)["X"])
        cc = CallCounter()
        sys.setprofile(cc)
        try:
            o = model(b.inp, lean=lean)
        finally:
            sys.setprofile(None)
        mx.eval(o["X"])
        guard.finite(o["X"], o["dP"], o["dE"], what="KBC forward")
        counts["chunked" if lean else "default"] = dict(numpy=cc.numpy, host=cc.host, names=sorted(cc.names))
    src = "".join(p.read_text() for p in SRC.glob("*.py"))
    cpu = src.count("mx.cpu") + src.count("stream=") + src.count("mx.linalg")
    record("6_gpu", dict(counts=counts, cpu_stream_uses_in_source=cpu, device=str(mx.default_device())))
    assert all(c["numpy"] == 0 and c["host"] == 0 for c in counts.values()) and cpu == 0


def test_6b_chunked_forward_matches_default():
    """The memory-bounded evaluation used at large N computes the same function."""
    mx.random.seed(0)
    ex = [e for e in val_set() if e["N"] == 256][0]
    model = KBCNet(variant("KBC-Full"))
    b = prepare(ex, model.cfg)
    a, c = (model(b.inp, lean=q) for q in (False, True))
    err = rel(np.array(a["dP"]), np.array(c["dP"], np.float64))
    record("6b_chunked", dict(rel_difference=err))
    assert err < 1e-3


# --------------------------------------------------------------------------- 7
@pytest.mark.parametrize("name", list(VARIANTS))
def test_7_finite_nonzero_gradients(name):
    mx.random.seed(0)
    model = KBCNet(variant(name))
    ex = [e for e in val_set() if e["N"] == 128][0]
    loss, rows = grad_report(model, prepare(ex, model.cfg))
    bad = [(k, fin, g) for k, fin, g in rows if not fin or g == 0.0]
    record(f"7_gradients/{name}", dict(loss=loss, tensors=len(rows), bad=len(bad),
                                       smallest_max_abs=min(g for _, _, g in rows)))
    assert np.isfinite(loss) and not bad, bad
