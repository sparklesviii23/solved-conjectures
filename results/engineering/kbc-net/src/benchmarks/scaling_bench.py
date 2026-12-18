"""Benchmark C: single-pass inference latency and peak memory, N = 256 .. 32768.

GMT-Net (K = 8, L = 8, trained Benchmark A weights when present) against the dense pair tensor
(c_z = 64, L = 6, same parameter budget; chunked inference). Before each run a footprint estimate is
compared with the 8 GB launch limit; a dense configuration above the limit is not launched and its
lower bounds are logged instead:
  memory >= one pair tensor  N^2 c_z 4 bytes,
  work   =  L (4 N^3 c_z [triangle multiplications] + 8 N^3 c_z [triangle attention]) flops.
Also measured: the multipole field alone against the exact O(N^2) sum (one fiber, H = 4), and the
time to extract the sparse coupling edges E_corr (exact screening for N <= 4096, sketch above).

Run:  python -m benchmarks.scaling_bench

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import mlx.core as mx
import numpy as np

from baselines.dense_pair_tensor import DenseConfig, DensePairTensor
from benchmarks import data as D
from benchmarks.embedding_bench import DENSE
from gmt import guard
from gmt.associative_coupling import topk_exact, topk_sketch
from gmt.model import GMTNet, variant
from gmt.near_strip import static_edges
from gmt.octree_fmm import build_forest, direct_field, fmm_field, principal_frame

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "gmt_scaling.json"
NS = (256, 512, 1024, 2048, 4096, 8192, 16384, 32768)
EXACT_CORR_MAX = 4096


def inputs(N, seed=0):
    rng = np.random.default_rng([77, N, seed])
    topo = D.make_topology(N, rng)
    feats = D.node_features(topo)
    M = D.ensemble(topo, 0, rng)
    t0 = time.perf_counter()
    if N <= EXACT_CORR_MAX:
        ci, cv = topk_exact(M, 4, 4)
        how = "exact"
    else:
        ci, cv = topk_sketch(M, 4, 4)
        how = "sketch"
    t_corr = time.perf_counter() - t0
    se = static_edges(N, 4, topo["chords"], ci, cv)
    adj = np.zeros((N, N), np.int32) if N <= 4096 else None
    if adj is not None and len(topo["chords"]):
        c = topo["chords"]
        adj[c[:, 0], c[:, 1]] = adj[c[:, 1], c[:, 0]] = 1
    return feats, M, se, adj, t_corr, how


def fiber_chunk(N, K=8):
    return max(1, min(K, 32768 // N))


def gmt_footprint(N, kc, d=128, d_f=32, deg=28):
    per_fiber = N * (deg * (2 * d_f + 30) * 4 * 4 + 3000 * 4 * 6)
    return kc * per_fiber + N * d * 4 * 40 + D.S_ENS * N * D.C_M * 4 * 4


def dense_chunk(N, heads=4):
    return int(max(1, min(64, 2 ** 28 // (heads * N * N))))


def dense_footprint(N, c_z, heads=4):
    return 5 * N * N * c_z * 4.0 + dense_chunk(N, heads) * N * N * heads * 4.0 * 2


def timed(fn, reps):
    ts = []
    for _ in range(reps):
        mx.reset_peak_memory()
        t0 = time.perf_counter()
        out = fn()
        ts.append(time.perf_counter() - t0)
    return float(np.median(ts)), mx.get_peak_memory() / 2 ** 20, out


def run_gmt(N, model):
    feats, M, se, _, t_corr, how = inputs(N)
    kc = fiber_chunk(N)
    est = gmt_footprint(N, kc)
    guard.check_footprint(est, f"GMT-Net N = {N}")
    model.set_fiber_chunk(kc if kc < model.cfg.K else None)
    f, Mm = mx.array(feats), mx.array(M)

    def fwd():
        o = model(f, Mm, se)
        mx.eval(o["X"], o["energy"])
        guard.finite(o["X"], o["energy"], what=f"GMT N={N}")
        return o
    fwd()                                                    # warm-up
    t, peak, _ = timed(fwd, 3 if N <= 8192 else 1)
    return dict(N=N, ms=t * 1e3, peak_mb=peak, est_gb=est / 2 ** 30, fiber_chunk=kc, corr_ms=t_corr * 1e3,
                corr_method=how)


def run_dense(N, model, c_z):
    est = dense_footprint(N, c_z)
    lb = dict(N=N, est_gb=est / 2 ** 30, mem_lower_bound_gb=N * N * c_z * 4 / 2 ** 30,
              flops=float(DENSE["L"] * 12 * N ** 3 * c_z))
    if not guard.fits(est):
        lb.update(skipped=True, reason=f"estimate {est / 2 ** 30:.1f} GB >= {guard.LAUNCH_GB} GB")
        return lb
    feats, M, _, adj, _, _ = inputs(N)
    model.cfg.chunk = dense_chunk(N)
    f, Mm, A = mx.array(feats), mx.array(M), mx.array(adj)

    def fwd():
        d = model(f, Mm, A, lean=True)
        mx.eval(d)
        guard.finite(d, what=f"dense N={N}")
        return d
    if N <= 512:
        fwd()
    t, peak, _ = timed(fwd, 3 if N <= 512 else 1)
    lb.update(ms=t * 1e3, peak_mb=peak, skipped=False, chunk=model.cfg.chunk)
    return lb


def run_field(N):
    rng = np.random.default_rng(N)
    d = rng.normal(size=(N, 3))
    X = np.cumsum(1.5 * d / np.linalg.norm(d, axis=1, keepdims=True), 0)
    mu, V, _ = principal_frame(X)
    Y = (X - mu) @ V
    Ym = mx.array(Y[None].astype(np.float32))
    q = mx.array(rng.normal(size=(1, N, 4)).astype(np.float32))
    t0 = time.perf_counter()
    f = build_forest(Y[None], 32, 0.5)
    t_tree = time.perf_counter() - t0

    def fm():
        p, g = fmm_field(Ym, q, f)
        mx.eval(p, g)
        return p, g
    fm()
    t_f, peak_f, (p, g) = timed(fm, 3)
    out = dict(N=N, tree_ms=t_tree * 1e3, fmm_ms=t_f * 1e3, fmm_peak_mb=peak_f,
               direct_fraction=len(f.near[0]) * f.ls ** 2 / N ** 2, m2l_pairs=sum(len(t) for t, _ in f.far))
    if N <= 16384:
        def dr():
            r = direct_field(Ym, q, chunk=max(64, 2 ** 22 // N))
            mx.eval(*r)
            return r
        t_d, peak_d, (pe, ge) = timed(dr, 1)
        out.update(direct_ms=t_d * 1e3, direct_peak_mb=peak_d,
                   rel_err=float(mx.sqrt(((p - pe) ** 2).sum() / (pe ** 2).sum()).item()))
    return out


def fit(xs, ys):
    a, b = np.polyfit(np.log(xs), np.log(ys), 1)
    return float(a)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", nargs="*", type=int, default=list(NS))
    a = ap.parse_args()
    guard.install()
    mx.random.seed(0)
    gmt = GMTNet(variant("GMT-Full"))
    ck = ROOT / "data" / "ckpt_GMT-Full.safetensors"
    if ck.exists():
        gmt.load_weights(str(ck))
    dense = DensePairTensor(DenseConfig(**DENSE))
    dk = ROOT / "data" / "ckpt_Dense.safetensors"
    if dk.exists():
        dense.load_weights(str(dk))
    res = dict(_meta=dict(gmt_weights=ck.name if ck.exists() else "init", dense_weights=dk.name if dk.exists() else "init",
                          K=8, L_gmt=8, dense=DENSE), gmt=[], dense=[], field=[])
    for N in a.ns:
        res["field"].append(run_field(N))
        print("field", res["field"][-1], flush=True)
        res["gmt"].append(run_gmt(N, gmt))
        print("gmt", res["gmt"][-1], flush=True)
        mx.clear_cache()
        res["dense"].append(run_dense(N, dense, DENSE["c_z"]))
        print("dense", res["dense"][-1], flush=True)
        mx.clear_cache()
        res["_meta"]["guard_peaks"] = guard.peaks()
        OUT.write_text(json.dumps(res, indent=1))
    g = [r for r in res["gmt"] if r["N"] >= 2048]
    dn = [r for r in res["dense"] if not r.get("skipped") and r["N"] >= 512]
    res["fits"] = dict(
        gmt_time_alpha_N_ge_2048=fit([r["N"] for r in g], [r["ms"] for r in g]) if len(g) > 1 else None,
        gmt_mem_beta_N_ge_2048=fit([r["N"] for r in g], [r["peak_mb"] for r in g]) if len(g) > 1 else None,
        dense_time_alpha_N_ge_512=fit([r["N"] for r in dn], [r["ms"] for r in dn]) if len(dn) > 1 else None,
        dense_mem_beta_N_ge_512=fit([r["N"] for r in dn], [r["peak_mb"] for r in dn]) if len(dn) > 1 else None,
        fmm_time_alpha_N_ge_2048=fit([r["N"] for r in res["field"] if r["N"] >= 2048],
                                     [r["fmm_ms"] for r in res["field"] if r["N"] >= 2048]),
        direct_time_alpha_N_ge_2048=fit([r["N"] for r in res["field"] if r["N"] >= 2048 and "direct_ms" in r],
                                        [r["direct_ms"] for r in res["field"] if r["N"] >= 2048 and "direct_ms" in r]))
    res["_meta"]["guard_peaks"] = guard.peaks()
    OUT.write_text(json.dumps(res, indent=1))
    print("fits", res["fits"])


if __name__ == "__main__":
    main()
