"""EXP 13 (v5): empirical Apple M4 Pro roofline, per-block FLOP model, v4 vs v5A stage breakdown.

1. Peak MLX GEMM throughput (fp32, bf16, fp16; 1024^3 and 4096^3) and sustained DRAM bandwidth
   (fp32 copy, fp16 a + b), each the median of repeated runs.
2. Analytic floating-point work of one block (outgoing; both maps a and b), term by term, from the
   structure (near / far lists, sampled fiber pairs). Effective TFLOPS = work / measured block time.
3. Stage breakdown (profiling hooks on, which add syncs) of v4-fast and v5A-fast at N = 2048 and 4096,
   and the hook-free block time of each.
4. Allocator cache cap: v5A-fast at N = 4096 with the cache capped at 128 MB, 256 MB, and at MLX's
   default, each in its own process (active peak, active + cache seen by the watchdog, block time).
Every subprocess runs under the 10.5 GB watchdog; every block output is checked for finiteness.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "experiments")]
OUT = ROOT / "results" / "v5_roofline.json"
C = 128


def gemm_and_bandwidth():
    import mlx.core as mx
    res = {}

    def med(f, n):
        mx.eval(f())
        ts = []
        for _ in range(n):
            mx.synchronize()
            t = time.perf_counter()
            mx.eval(f())
            mx.synchronize()
            ts.append(time.perf_counter() - t)
        return float(np.median(ts))

    for dt in (mx.float32, mx.bfloat16, mx.float16):
        for n in (1024, 4096):
            a = mx.random.normal((n, n)).astype(dt)
            b = mx.random.normal((n, n)).astype(dt)
            mx.eval(a, b)
            s = med(lambda: a @ b, 20 if n == 1024 else 6)
            res[f"gemm_{str(dt).split('.')[-1]}_{n}_tflops"] = 2 * n ** 3 / s / 1e12
    x = mx.random.normal((2 ** 26,))
    mx.eval(x)
    res["copy_fp32_gbs"] = 2 * x.nbytes / med(lambda: x * 1.0001, 10) / 1e9
    h = x.astype(mx.float16)
    mx.eval(h)
    res["add_fp16_gbs"] = 3 * h.nbytes / med(lambda: h + h, 10) / 1e9
    return res


def block_flops(eng, C=C, Ch=C):
    """Analytic work of one v4/v5 block (outgoing), in FLOP, by term."""
    from planar_trimul.dlra_bug import sample_partners
    from planar_trimul.v5_csr import CSRTables
    T = CSRTables(eng.far)
    E, F, M, b, r, p = T.E, T.F, eng.m, eng.b, eng.r, eng.p
    us, _ = sample_partners(eng.far, None, eng.s_blocks)
    S = 2 * len(us)  # row and column fibers
    f = {
        "near a,b maps": 2 * E * b * b * C * 4 * Ch,
        "skeleton restrict (z)": 2 * F * C * (p * r * r + p * p * r),
        "skeleton a,b maps": 2 * F * p * p * C * 4 * Ch,
        "lift a, b": 2 * 2 * F * Ch * (r * p * p + r * r * p),
        "fiber pass AB (maps + Grams)": 2 * S * b * p * C * 4 * Ch + 2 * S * b * b * p * 2 * Ch,
        "fiber pass C (maps + Grams)": 2 * S * b * p * (C * C + Ch * C) + 2 * S * b * b * p * C,
        "near projections": 2 * E * Ch * (4 * b * b * r + 2 * r * b * r),
        "far x far GEMM": 2 * Ch * (M * r) ** 3,
        "T1 near x near": 2 * T.n_t1 * Ch * b ** 3,
        "T2 + T3 + far terms of near outputs": 2 * (T.n_t2 + T.n_t3) * Ch * b * r * r + 2 * 2 * E * Ch * b * b * r,
        "stage C near update": 2 * E * b * b * (C * C + Ch * C),
        "stage C far update": 2 * F * (C + Ch) * (p * r * r + p * p * r) + 2 * F * p * p * (C * C + Ch * C)
                              + 2 * F * C * (r * p * p + r * r * p),
    }
    f["total"] = sum(f.values())
    return f


def _engine(kind, lay, far, **kw):
    import mlx.core as mx
    from planar_trimul.v4_engine import V4Engine
    from planar_trimul.v5_engine import V5Engine
    base = dict(rank=12, p=12, groups=1, dtype=mx.float16, core_dtype=mx.bfloat16, near_bits=8)
    base.update(kw)
    return (V5Engine if kind == "v5" else V4Engine)(lay, far, **base)


def worker_breakdown(n, kind, cache_mb=None):
    import memguard
    guard = memguard.install(10.5)
    import mlx.core as mx
    from exp5_persistent_metal_bench import Source
    from graph_families import family_a
    from planar_trimul import build_layout, leaf_plan
    from planar_trimul.layer import TriangleStack
    from planar_trimul.persistent_h2 import BlockParams
    from planar_trimul.v3_engine import V3Engine
    g = family_a(n, 0)
    lay = build_layout(g, "dual_tree", b=64)
    plan = leaf_plan(g, lay, 1.0)
    kw = {}
    if kind == "v5":
        kw = dict(contract_chunk=32, cache_mb=cache_mb if cache_mb != "default" else None)
    else:
        kw = dict(cache_gb=None if cache_mb == "default" else 1.0)
    eng = _engine(kind, lay, plan.far.numpy(), **kw)
    z = eng.compress(Source(g, lay).rows, C)
    prm = BlockParams.from_torch(TriangleStack(1, C, C, seed=0).blocks[0], mx.float16)
    for _ in range(2):
        z = eng.block(z, prm)
    ts = []
    for _ in range(4):
        mx.synchronize()
        t = time.perf_counter()
        z = eng.block(z, prm)
        mx.eval(z.core)
        mx.synchronize()
        ts.append((time.perf_counter() - t) * 1e3)
    assert bool(mx.all(mx.isfinite(z.core.astype(mx.float32))))
    import gc
    gc.collect()
    mx.reset_peak_memory()
    z = eng.block(z, prm)
    mx.synchronize()
    peak = mx.get_peak_memory() / 2 ** 30
    eng.prof = {}

    def wrap(obj, name, label):
        f = getattr(obj, name)

        def w(*a, **k):
            mx.synchronize()
            t = time.perf_counter()
            r = f(*a, **k)
            mx.synchronize()
            eng.prof[label] = eng.prof.get(label, 0.0) + (time.perf_counter() - t) * 1e3
            eng._t_mark = time.perf_counter()
            return r
        setattr(obj, name, w)

    wrap(eng, "_fiber_bases", "fiber passes (A and C)")
    wrap(eng, "stage_c", "stage C total (incl. its fiber pass)")
    z = eng.block(z, prm)
    mx.synchronize()
    fl = block_flops(eng)
    row = dict(n=n, kind=kind, cache_mb=cache_mb, ms=float(np.median(ts)), active_peak_gb=peak,
               guard_max_gb=guard.max_seen_gb, breakdown_ms=eng.prof, flops=fl,
               eff_tflops=fl["total"] / (np.median(ts) / 1e3) / 1e12, load=os.getloadavg()[0])
    print("ROW " + json.dumps(row), flush=True)


def run_worker(*args):
    from exp14_v5_benchmark import footprint_gb
    est = footprint_gb(int(args[0]), "v5a_fast_q8" if args[1] == "v5" else "v4_fast")
    if est > 8.0:  # the pre-launch rule of every v5 benchmark
        return dict(args=args, skipped=f"estimated {est:.1f} GB > 8 GB")
    p = subprocess.run([sys.executable, __file__, "worker", *map(str, args)], capture_output=True, text=True)
    line = [x for x in p.stdout.splitlines() if x.startswith("ROW ")]
    if not line:
        return dict(args=args, failed=(p.stdout + p.stderr).strip().splitlines()[-1:])
    return json.loads(line[-1][4:])


def main():
    import memguard
    memguard.install(10.5)
    out = dict(machine=dict(load=os.getloadavg(), top=subprocess.run(["ps", "-Ao", "pcpu,comm", "-r"], capture_output=True,
                                                                      text=True).stdout.splitlines()[1:6]))
    out["peaks"] = gemm_and_bandwidth()
    print(out["peaks"], flush=True)
    out["breakdown"] = []
    for n in (2048, 4096):
        for kind in ("v4", "v5"):
            row = run_worker(n, kind, 256)
            out["breakdown"].append(row)
            print({k: row.get(k) for k in ("n", "kind", "ms", "active_peak_gb", "eff_tflops")}, flush=True)
    out["cache"] = []
    for cm in (128, 256, "default"):
        row = run_worker(4096, "v5", cm)
        out["cache"].append(row)
        print({k: row.get(k) for k in ("cache_mb", "ms", "active_peak_gb", "guard_max_gb")}, flush=True)
    OUT.write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "worker":
        cm = sys.argv[4]
        worker_breakdown(int(sys.argv[2]), sys.argv[3], cm if cm == "default" else float(cm))
    else:
        main()
