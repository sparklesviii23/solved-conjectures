"""Numerical invariants. Vlad-Andrei Pomirleanu."""
import json,pickle,time
from pathlib import Path
import numpy as np
import torch as mx
import pytest
from kbc_torch import criteria as Cr, krein as Kr
from kbc_torch.data import prepare, sample_modes
from kbc_torch.model import KBCNet, VARIANTS, variant
from kbc_torch.pairs import build_support, edge_dot, factors, to_dense, transpose, triangle_product
from kbc_torch.train import loss_terms
from kbc_torch.checks import finite

gpu=mx.cuda.is_available()
if not gpu:
    from gmt import guard
    guard.install()
    mx.set_num_threads(4)
mx.set_default_device("cuda" if gpu else "cpu")
mx.set_float32_matmul_precision("highest")

def array(x,*args):
    if isinstance(x,mx.Tensor):
        x=finite(x).detach().cpu().numpy()
    return np.asarray(x,*args)

def record(key,value):
    p=Path("results/invariants_"+("cuda" if gpu else "cpu")+".json")
    d=json.loads(p.read_text()) if p.exists() else {}
    d[key]=value
    p.write_text(json.dumps(d,indent=2,allow_nan=False))

def val_set():
    return [e for e in pickle.loads(Path("data/bench_a_val.pkl").read_bytes()) if e["check"]["valid"]]

@mx.no_grad()
def predict(m,b):
    o=m.eval()(b.inp)
    return array(o["X"]),o

def grad_report(m,b):
    loss,_=loss_terms(m,b)
    finite(loss).backward()
    return loss.item(),[(k,bool(mx.isfinite(p.grad).all()),p.grad.abs().max().item()) for k,p in m.named_parameters()]

def kabsch_rmsd(P, Q, reflection=True):
    P = np.asarray(P, np.float64) - np.mean(P, 0)
    Q = np.asarray(Q, np.float64) - np.mean(Q, 0)
    if P.shape[1] != Q.shape[1]:            # embed the lower-dimensional set with zero coordinates
        k = max(P.shape[1], Q.shape[1])
        P = np.pad(P, ((0, 0), (0, k - P.shape[1])))
        Q = np.pad(Q, ((0, 0), (0, k - Q.shape[1])))
    U, s, Vt = np.linalg.svd(P.T @ Q)
    if not reflection and np.linalg.det(U @ Vt) < 0:
        s[-1] = -s[-1]
    e = (P ** 2).sum() + (Q ** 2).sum() - 2 * s.sum()
    return float(np.sqrt(max(e, 0.0) / len(P)))


def dmat(X):
    X = np.asarray(X, np.float64)
    return np.linalg.norm(X[:, None] - X[None], axis=-1)


def f32(x):
    return mx.tensor(np.asarray(x, np.float32))


def rel(A, B):
    return float(np.linalg.norm(array(A, np.float64) - B) / np.linalg.norm(B))


def random_support(rng, N, K, p, density, Kt, pivots=None):
    adj = np.triu(rng.random((N, N)) < density, 1)
    adj |= adj.T
    nbr, valid = np.zeros((N, K), np.int32), np.zeros((N, K), bool)
    for i in range(N):
        j = np.nonzero(adj[i])[0][:K]
        nbr[i, :len(j)], valid[i, :len(j)] = j, True
    piv = np.arange(N)[:p] if pivots is None else pivots
    return build_support(mx.tensor(piv.astype(np.int32)), mx.tensor(nbr), mx.tensor(valid), Kt)


def on_support(Z, sup):
    """Values of a background-plus-edges state with every edge value taken from Z (N, N, C)."""
    p = array(sup.piv)
    nb, ok = array(sup.nbr), array(sup.valid)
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
    nb, ok = array(sp.nbr), array(sp.valid)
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
    Y = array(triangle_product(*states, sp, eps, ref), np.float64)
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
        nb, ok = array(sup.nbr), array(sup.valid)
        i = np.arange(N)[:, None]
        pv = array(sup.piv)
        S = rng.normal(size=(N, 32, C)) * ok[..., None]
        h = f32(np.concatenate([bg[:, pv], bg[pv].transpose(1, 0, 2), (bg[i, nb] + S) * ok[..., None]], 1))
        W1, W2 = (f32(rng.normal(size=(C, C)) / np.sqrt(C)) for _ in range(2))

        def phi(z):                                                     # LayerNorm + gated linear map
            z = mx.nn.functional.layer_norm(z,(C,))
            return mx.sigmoid(z @ W1) * mx.tanh(z @ W2)
        want = phi(h)
        Ut, Vt, St = factors(want, sup, 1e-2)
        got = (St + edge_dot(Ut, Vt, sup)).permute(1, 2, 0)
        v = sup.valid[..., None]
        worst = max(worst, float(mx.abs((got - want[:, 2 * p:]) * v).max().item()))
        full = array(phi(f32(bg)), np.float64)
        off[str(N)] = rel(array(Ut @ Vt.swapaxes(-1, -2)).transpose(1, 2, 0), full)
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


@pytest.mark.skipif(not gpu,reason="CUDA timing required")
def test_3_sample_modes_snr_and_time():
    r_model = variant("KBC-Full").r_s
    ranks = (8, 16, 24, 32, 64)
    tab = {str(r): dict(cosine=[], covariance=[]) for r in ranks}
    for e in val_set():
        M = mx.tensor(e["M"])
        for r in ranks:
            c, k = scores(array(sample_modes(M, r), np.float64))
            tab[str(r)]["cosine"].append(seg_snr(c, e))
            tab[str(r)]["covariance"].append(seg_snr(k, e))
    snr = {r: {k: float(np.mean(v)) for k, v in q.items()} for r, q in tab.items()}
    raw = snr["64"]["cosine"]
    keep = {r: {k: v / raw for k, v in q.items()} for r, q in snr.items()}
    N = Cr.N_MAX
    M = mx.randn((64,N,4))
    mx.cuda.synchronize()
    ts = []
    for _ in range(12):
        t0 = time.perf_counter()
        out=sample_modes(M,r_model)
        mx.cuda.synchronize()
        ts.append((time.perf_counter() - t0) * 1e3)
        finite(out)
    ms = float(np.median(ts[2:]))
    kept = keep[str(r_model)]["covariance"]
    record("3_sample_modes", dict(r_s=r_model, snr=snr, kept_vs_raw_cosine=keep, raw_segment_snr=raw, kept=kept,
                                  threshold=Cr.SNR_KEEP_MIN, ms_at_N_max=ms, ms_threshold=Cr.SVD_MS_MAX, N=N))
    assert kept > Cr.SNR_KEEP_MIN
    assert ms < Cr.SVD_MS_MAX


# --------------------------------------------------------------------------- 4
@pytest.mark.skipif(not gpu,reason="CUDA allocation required")
def test_4_krein_operator_and_spectral_start():
    rng = np.random.default_rng(4)
    op_err, rmsd, cross = 0.0, {}, {}
    for N in (128, 512, 4096):
        X = np.cumsum(rng.normal(size=(N, 3)), 0)
        X = (X - X.mean(0)) / X.std()
        Up, Um = Kr.krein_lift(f32(X))
        if N <= 512:
            D2 = dmat(X) ** 2
            op_err = max(op_err, rel(Up @ Up.T - Um @ Um.T, D2))
        op = lambda v: Up @ (Up.T @ v) - Um @ (Um.T @ v)                # noqa: E731
        start = mx.tensor(rng.normal(size=(N, Kr.Q_SUB)).astype(np.float32))
        mx.cuda.reset_peak_memory_stats() if gpu else None
        X3, w = Kr.schoenberg(op, start, floor_rel=1e-7)
        finite(X3)
        peak = mx.cuda.max_memory_allocated() if gpu else None
        rmsd[str(N)] = kabsch_rmsd(array(X3), X)
        # completion from p = 24 pivot columns only
        piv = np.sort(rng.permutation(N)[:24])
        C = f32(((X[:, None] - X[piv][None]) ** 2).sum(-1))
        W = Kr.symmetric_pinv(C[mx.tensor(piv)], 1e-3, 2)
        Xc, _ = Kr.schoenberg(Kr.distance_operator(C, W, None, None), C @ mx.tensor(rng.normal(size=(24, 12)).astype(np.float32)))
        cross[str(N)] = kabsch_rmsd(array(Xc), X)
    no_dense = gpu and peak < 4 * 4096 ** 2                                     # below one N x N float32 matrix
    worst = max(rmsd.values())
    record("4_krein", dict(operator_rel_error=op_err, threshold=Cr.KREIN_TOL, rmsd=rmsd, worst_rmsd=worst,
                           rmsd_threshold=Cr.SPECTRAL_RMSD_MAX, rmsd_from_24_pivot_columns=cross,
                           peak_bytes_N4096=peak, dense_matrix_bytes_N4096=4 * 4096 ** 2))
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
    Dx = dmat(X)
    noise = rng.normal(size=(N, N)) * 0.2
    Dn = np.abs(Dx * (1 + (noise + noise.T) / 2))
    w = rng.uniform(0.2, 2.0, size=(N, N))
    w = (w + w.T) / 2
    nb, ok, pv = array(sup.nbr), array(sup.valid), array(sup.piv)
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
        return array(Kr.separate(Y, 1.15), np.float64)
    a, b = solve(X0), solve(X0 @ R.T + t)
    eq = float(np.linalg.norm(b - (a @ R.T + t)) / np.linalg.norm(a - a.mean(0)))
    # network output: Cayley-Menger rank and the triangle inequality
    mx.manual_seed(5)
    ex = [e for e in val_set() if e["N"] == 256][0]
    model = KBCNet(variant("KBC-Full"))
    Xo, _ = predict(model, prepare(ex, model.cfg))
    s = np.linalg.svd(dmat(Xo) ** 2, compute_uv=False)
    Do = dmat(Xo)
    tri = rng.integers(0, len(Xo), size=(2 ** 21, 3))
    u, v, z = (Do[tri[:, k], tri[:, (k + 1) % 3]] for k in range(3))
    viol = int(((u > v + z + 1e-9) | (v > u + z + 1e-9) | (z > u + v + 1e-9)).sum())
    cm = float(s[5] / s[0])
    record("5_geometry", dict(stress=st, strictly_decreasing=bool((drops < 0).all()), largest_change=float(drops.max()),
                              equivariance=eq, equiv_threshold=Cr.EQUIV_TOL, sigma6_over_sigma1=cm,
                              cm_threshold=Cr.CM_TOL, triangle_violations=viol, triples=len(tri)))
    assert (drops < 0).all()
    assert eq < Cr.EQUIV_TOL and cm < Cr.CM_TOL and viol == 0 and len(tri) >= Cr.TRIPLES_MIN
@pytest.mark.skipif(not gpu,reason="CUDA required")
def test_6_gpu_only_forward():
    from torch.utils._python_dispatch import TorchDispatchMode
    class DeviceCheck(TorchDispatchMode):
        def __torch_dispatch__(self,func,types,args=(),kwargs=None):
            assert func!=mx.ops.aten._local_scalar_dense.default
            result=func(*args,**(kwargs or {}))
            for x in mx.utils._pytree.tree_leaves(result):
                if isinstance(x,mx.Tensor):
                    assert x.is_cuda, str(func)
            return result
    model=KBCNet(variant("KBC-Full")).eval()
    b=prepare(val_set()[0],model.cfg)
    with mx.no_grad(),DeviceCheck():
        model(b.inp)
    record("6_gpu",dict(host_transfers=0))

@mx.no_grad()
def test_6b_chunked_forward_matches_default():
    """The memory-bounded evaluation used at large N computes the same function."""
    mx.manual_seed(0)
    ex = [e for e in val_set() if e["N"] == 256][0]
    model = KBCNet(variant("KBC-Full"))
    b = prepare(ex, model.cfg)
    a, c = (model(b.inp, lean=q) for q in (False, True))
    err = rel(array(a["dP"]), array(c["dP"], np.float64))
    record("6b_chunked", dict(rel_difference=err))
    assert err < 1e-3


# --------------------------------------------------------------------------- 7
@pytest.mark.parametrize("name", list(VARIANTS))
def test_7_finite_nonzero_gradients(name):
    mx.manual_seed(0)
    model = KBCNet(variant(name))
    ex = [e for e in val_set() if e["N"] == 128][0]
    loss, rows = grad_report(model, prepare(ex, model.cfg))
    bad = [(k, fin, g) for k, fin, g in rows if not fin or g == 0.0]
    record(f"7_gradients/{name}", dict(loss=loss, tensors=len(rows), bad=len(bad),
                                       smallest_max_abs=min(g for _, _, g in rows)))
    assert np.isfinite(loss) and not bad, bad
