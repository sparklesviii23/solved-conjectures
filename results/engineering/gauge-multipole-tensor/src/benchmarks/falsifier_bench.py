"""Benchmark D: negative control. An intrinsically 10-dimensional target that no R^3 output can fit.

Target. Points y_i ~ N(0, 2.5^2 I_10), i = 1..N, N in {64, 128}; target distances d_ij = |y_i - y_j|.
The squared-distance matrix D o D = |y_i|^2 + |y_j|^2 - 2 y_i.y_j has rank 12 (= 10 + 2) and is not
the distance matrix of any point set in R^3 (rank <= 5).
Inputs. Node features carry no geometry (12 sinusoids of i, 8 zeros); no chords. The ensemble
M_sic = a (y_i / 2.5) . w_sc / sqrt(10) + 0.3 n_sic with w_sc ~ N(0, I_10), n ~ N(0, 1), a = 1, so
M^T M / S estimates the Gram matrix of y: the information is present for both models.

Floors for any R^3 output X:
  * rigorous (Eckart-Young): |D o D - D_X o D_X|_F >= sqrt(sum_{k > 5} s_k(D o D)^2);
  * achieved 3D fit: SMACOF stress minimisation from the classical-MDS start (an upper estimate of the
    best R^3 distance error).
Metrics: relative errors |d_hat - d|_F / |d|_F and |d_hat^2 - d^2|_F / |d^2|_F on the test set.
GMT-Net is scored on its R^3 output; the dense pair tensor on its raw N x N output (unconstrained)
and on its MDS-3D coordinates.

Run:  python -m benchmarks.falsifier_bench --budget 300

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import mlx.core as mx
import numpy as np

from baselines.dense_pair_tensor import DenseConfig, DensePairTensor
from benchmarks import data as D
from benchmarks.embedding_bench import DENSE
from benchmarks.train import is_gmt, predict, prepare, train
from gmt import guard
from gmt.model import GMTNet, n_params, variant

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "falsifier.json"
DIM = 10
SIZES = (64, 128)
SPLIT = dict(train=(0, 64), val=(500, 12), test=(900, 16))


def make(N, seed):
    rng = np.random.default_rng([10, N, seed])
    y = rng.normal(size=(N, DIM)) * 2.5
    W = rng.normal(size=(D.S_ENS, D.C_M, DIM))
    M = np.einsum("nk,sck->snc", y / 2.5, W) / np.sqrt(DIM) + 0.3 * rng.normal(size=(D.S_ENS, N, D.C_M))
    i = np.arange(N)
    f = []
    for P in (4, 8, 16, 32, 64, 128):
        f += [np.sin(2 * np.pi * i / P), np.cos(2 * np.pi * i / P)]
    feats = np.concatenate([np.stack(f, 1), np.zeros((N, D.N_IN - 12))], 1).astype(np.float32)
    return dict(N=N, seed=seed, variant=0, X=y.astype(np.float32), feats=feats, M=M.astype(np.float32),
                chords=np.zeros((0, 2), np.int64), segs=[], contacts=[], check=dict(valid=True))


def split(name):
    s, n = SPLIT[name]
    return [make(N, s + k) for N in SIZES for k in range(n)]


def smacof(Dt, X0, iters=500):
    """Guttman-transform stress majorisation in R^3 (unit weights)."""
    X = X0.copy()
    N = len(Dt)
    for _ in range(iters):
        Dx = D.dmat(X)
        Bm = -np.where(Dx > 1e-12, Dt / np.maximum(Dx, 1e-12), 0.0)
        Bm[np.diag_indices(N)] = -Bm.sum(1)
        Xn = Bm @ X / N
        if np.abs(Xn - X).max() < 1e-9:
            X = Xn
            break
        X = Xn
    return X


def floors(ex):
    from baselines.dense_pair_tensor import classical_mds
    Dt = D.dmat(ex["X"])
    s = np.linalg.svd(Dt ** 2, compute_uv=False)
    rig = float(np.sqrt((s[5:] ** 2).sum() / (s ** 2).sum()))
    X3 = smacof(Dt, classical_mds(Dt, 3))
    D3 = D.dmat(X3)
    return dict(rank_sq=int((s > 1e-9 * s[0]).sum()), sigma6_over_sigma1=float(s[5] / s[0]),
                rigorous_sq_floor=rig, smacof_dist=rel(D3, Dt), smacof_sq=rel(D3 ** 2, Dt ** 2))


def rel(A, B):
    return float(np.linalg.norm(A - B) / np.linalg.norm(B))


def score(model, b):
    Xp, extra = predict(model, b)
    Dt = D.dmat(b.ex["X"])
    out = dict(N=b.N)
    D3 = D.dmat(Xp)
    out.update(dist=rel(D3, Dt), sq=rel(D3 ** 2, Dt ** 2))
    if not is_gmt(model):
        Dr = extra["D_raw"]
        out.update(raw_dist=rel(Dr, Dt), raw_sq=rel(Dr ** 2, Dt ** 2))
    return out


def block_errors(model, batches):
    """GMT-Net: relative distance error of the selected fiber in its native dimension after each block."""
    rows = []
    for b in batches:
        rec = []
        o = model(b.feats, b.M, b.se, record=rec)
        k = int(mx.argmin(o["energy"]).item())
        Dt = D.dmat(b.ex["X"])
        rows.append([rel(D.dmat(np.array(X[k], np.float64)), Dt) for X in rec])
    return dict(labels=["init"] + [str(i) for i in range(len(rows[0]) - 1)],
                dims=[None] + list(model.cfg.schedule), rel_dist=np.mean(rows, 0).tolist(),
                rel_dist_sd=np.std(rows, 0).tolist())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=float, default=300.0)
    ap.add_argument("--only", nargs="*", default=["Dense", "GMT-Full"])
    a = ap.parse_args()
    guard.install()
    tr, va, te = ([prepare(e) for e in split(s)] for s in ("train", "val", "test"))
    res = json.loads(OUT.read_text()) if OUT.exists() else {}
    fl = [floors(b.ex) for b in te]
    res["floors"] = {k: float(np.mean([f[k] for f in fl])) for k in fl[0]}
    res["floors_by_N"] = {str(N): {k: float(np.mean([f[k] for f, b in zip(fl, te) if b.N == N])) for k in fl[0]}
                          for N in SIZES}
    res["_meta"] = dict(budget_s=a.budget, dim=DIM, sizes=list(SIZES), split={k: v[1] for k, v in SPLIT.items()})
    for name in a.only:
        mx.random.seed(0)
        model = DensePairTensor(DenseConfig(**DENSE)) if name == "Dense" else GMTNet(variant(name))
        print(f"== {name}: {n_params(model):,} parameters", flush=True)
        info = train(model, tr, va, a.budget, log=lambda m: print(m, flush=True))
        rows = [score(model, b) for b in te]
        r = dict(params=n_params(model), train=info, rows=rows,
                 test={k: float(np.mean([x[k] for x in rows])) for k in rows[0] if k != "N"},
                 test_by_N={str(N): {k: float(np.mean([x[k] for x in rows if x["N"] == N])) for k in rows[0]
                                     if k != "N"} for N in SIZES})
        if is_gmt(model):
            r["blocks"] = block_errors(model, te)
        res[name] = r
        print("  ", r["test"], flush=True)
        OUT.write_text(json.dumps(res, indent=1))
    res["_meta"]["guard_peaks"] = guard.peaks()
    OUT.write_text(json.dumps(res, indent=1))
    print("floors", res["floors"])


if __name__ == "__main__":
    main()
