"""EXP 3: wall-clock latency and working memory, dense vs flat H^2 vs hierarchical tree.

N in {128, ..., 4096}, C_h = 128, b = 64, r in {8, 16, 32}, family A graph (spectral 2D
ordering, eta = 1). Channels are processed in chunks of ``cc`` so the working set stays
well below the 12 GB budget; the reported latency for C_h = 128 is (128 / cc) times the
median chunk latency (10 timed runs after 3 warm-up runs). Inputs are generated outside
the timed region and are already in leaf order (the permutation is applied once per stack).

Usage: python experiments/exp3_scaling_benchmark.py {cpu|mps|mlx} [--quick]
"""
from __future__ import annotations

import gc
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "experiments")]
from graph_families import family_a  # noqa: E402
from memtrack import peak_mb  # noqa: E402
from planar_trimul import H2Config, H2Operator, build_layout, flop_model, leaf_plan, tree_partition  # noqa: E402
from planar_trimul.htree_trimul import htree_trimul_permuted  # noqa: E402

C_H = 128
B = 64
NS = [128, 256, 512, 1024, 2048, 4096]
RANKS = [8, 16, 32]


def chunk_for(n: int, device: str) -> int:
    if n >= 8192:
        return 1
    if device == "mlx":
        return {4096: 2, 2048: 8, 1024: 32}.get(n, 128)
    return {4096: 4, 2048: 16, 1024: 32}.get(n, 128)


def sync(device):
    if device == "mps":
        torch.mps.synchronize()


def time_torch(fn, device, warmup=3, reps=10):
    with torch.no_grad():
        for _ in range(warmup):
            fn()
        sync(device)
        ts = []
        for _ in range(reps):
            t0 = time.perf_counter()
            fn()
            sync(device)
            ts.append((time.perf_counter() - t0) * 1e3)
    return float(np.median(ts)), float(np.percentile(ts, 25)), float(np.percentile(ts, 75))


def slope(ns, ts):
    ns, ts = np.asarray(ns, float), np.asarray(ts, float)
    keep = ns >= 512
    return float(np.polyfit(np.log(ns[keep]), np.log(ts[keep]), 1)[0]) if keep.sum() >= 2 else float("nan")


def run_torch(device: str, ns, ranks, reps):
    rows = []
    for n in ns:
        g = family_a(n, seed=0)
        lay = build_layout(g, "planar_2d_spectral", b=B, pow2_leaves=True)
        plan = leaf_plan(g, lay, eta=1.0)
        part = tree_partition(g, lay, eta=1.0)
        cc = chunk_for(n, device)
        gen = torch.Generator().manual_seed(n)
        A = torch.randn(cc, lay.n_pad, lay.n_pad, generator=gen).to(device)
        Bm = torch.randn(cc, lay.n_pad, lay.n_pad, generator=gen).to(device)
        scale = C_H / cc
        base = dict(device=device, n=n, n_pad=lay.n_pad, chunk=cc, far_fraction=plan.far_fraction,
                    mean_near_degree=plan.mean_near_degree, max_near_degree=plan.near_degree,
                    tree_blocks=part.block_count(), tree_csp=part.sparsity_constant())
        med, q1, q3 = time_torch(lambda: A @ Bm.transpose(-1, -2), device, reps=reps)
        mem = peak_mb(lambda a, b: a @ b.transpose(-1, -2), A, Bm)
        rows.append(dict(base, method="dense", rank=0, ms=med * scale, q1=q1 * scale, q3=q3 * scale,
                         work_mb_per_ch=mem / cc, flops=flop_model(lay.n_pad, B, 1, 1, 0, 1, C_H)["dense"]))
        print(rows[-1], flush=True)
        for r in ranks:
            op = H2Operator(plan, H2Config(rank=r), device)
            med, q1, q3 = time_torch(lambda: op(A, Bm), device, reps=reps)
            mem = peak_mb(op, A, Bm)
            fl = flop_model(lay.n_pad, B, op.r, op.s, plan.far_fraction, plan.mean_near_degree, C_H)["h2_total"]
            rows.append(dict(base, method="h2", rank=r, ms=med * scale, q1=q1 * scale, q3=q3 * scale,
                             work_mb_per_ch=mem / cc, flops=fl))
            print(rows[-1], flush=True)
            del op
        if 16 in ranks:
            fn = lambda: htree_trimul_permuted(A, Bm, part, 16)  # noqa: E731
            med, q1, q3 = time_torch(fn, device, reps=reps)
            mem = peak_mb(lambda a, b: htree_trimul_permuted(a, b, part, 16), A, Bm)
            rows.append(dict(base, method="htree", rank=16, ms=med * scale, q1=q1 * scale, q3=q3 * scale,
                             work_mb_per_ch=mem / cc, flops=float("nan")))
            print(rows[-1], flush=True)
        del A, Bm
        gc.collect()
        if device == "mps":
            torch.mps.empty_cache()
    return rows


def run_mlx(ns, ranks, reps):
    import mlx.core as mx

    from planar_trimul import mlx_kernels as mk

    def measure(fn, *args):
        for _ in range(3):
            mx.eval(fn(*args))
        ts = []
        for _ in range(reps):
            t0 = time.perf_counter()
            mx.eval(fn(*args))
            ts.append((time.perf_counter() - t0) * 1e3)
        gc.collect()
        mx.clear_cache()
        base = mx.get_active_memory()
        mx.reset_peak_memory()
        out = fn(*args)
        mx.eval(out)
        peak = mx.get_peak_memory() - base
        del out
        return float(np.median(ts)), float(np.percentile(ts, 25)), float(np.percentile(ts, 75)), peak / 2 ** 20

    rows = []
    for n in ns:
        g = family_a(n, seed=0)
        lay = build_layout(g, "planar_2d_spectral", b=B, pow2_leaves=True)
        plan = leaf_plan(g, lay, eta=1.0)
        cc = chunk_for(n, "mlx")
        scale = C_H / cc
        base = dict(device="mlx", n=n, n_pad=lay.n_pad, chunk=cc, far_fraction=plan.far_fraction,
                    mean_near_degree=plan.mean_near_degree, max_near_degree=plan.near_degree)
        mx.random.seed(n)
        for dt, tag in ((mx.float32, "fp32"), (mx.float16, "fp16")):
            A = mx.random.normal((cc, lay.n_pad, lay.n_pad)).astype(dt)
            Bm = mx.random.normal((cc, lay.n_pad, lay.n_pad)).astype(dt)
            mx.eval(A, Bm)
            med, q1, q3, mem = measure(mk.dense_trimul, A, Bm)
            rows.append(dict(base, method=f"dense_{tag}", rank=0, ms=med * scale, q1=q1 * scale, q3=q3 * scale,
                             work_mb_per_ch=mem / cc))
            print(rows[-1], flush=True)
            for r in (ranks if tag == "fp32" else [16]):
                op = mk.MLXH2(H2Operator(plan, H2Config(rank=r), "cpu"), dtype=dt)
                med, q1, q3, mem = measure(op, A, Bm)
                rows.append(dict(base, method=f"h2_{tag}", rank=r, ms=med * scale, q1=q1 * scale, q3=q3 * scale,
                                 work_mb_per_ch=mem / cc))
                print(rows[-1], flush=True)
            del A, Bm
            gc.collect()
            mx.clear_cache()
    return rows


def main():
    device = sys.argv[1]
    quick = "--quick" in sys.argv
    ns = NS[:4] if quick else NS
    extra = [int(a.split("=")[1]) for a in sys.argv if a.startswith("--ns=")]
    if extra:
        ns = extra
    reps = 3 if quick else 10
    torch.set_num_threads(8)
    rows = run_mlx(ns, RANKS, reps) if device == "mlx" else run_torch(device, ns, RANKS, reps)
    summary = {}
    for meth in sorted({(r["method"], r["rank"]) for r in rows}):
        sel = [r for r in rows if (r["method"], r["rank"]) == meth]
        summary[f"{meth[0]}_r{meth[1]}"] = slope([r["n"] for r in sel], [r["ms"] for r in sel])
    tag = "_quick" if quick else (f"_n{'_'.join(map(str, ns))}" if extra else "")
    out = ROOT / "results" / f"exp3_{device}{tag}.json"
    out.write_text(json.dumps(dict(rows=rows, slopes=summary), indent=1))
    print("slopes", summary)


if __name__ == "__main__":
    main()
