"""EXP 14 (v5): same-run benchmark of dense / v3 / v4 / v5A / v5B (family A, dual tree, b = 64, C = 128).

Every (N, method) point runs in its own subprocess under the 5 ms 10.5 GB watchdog, after a pre-launch
footprint estimate (no launch above 8 GB). One-block points: 2 warm-up blocks, then the median of
``reps`` chained blocks; peak = absolute MLX active peak over one block; ``guard_max_gb`` = the
watchdog's maximum of active + cache over the whole process. 48-block points: compression, then 48
distinct blocks (TriangleStack(48) parameters), finiteness checked after every block.

Methods
  dense_fp16      dense gated block (row-chunked MLX), N <= 2048
  v3_fast         V3Engine G 1, r 12, p 12
  v4_fast         V4Engine G 1, r 12, p 12, simdgroup near kernel, bf16 cores, int8 near store
  v5a_fast        V5Engine G 1, r 12, p 12, fp16 near store, bf16 cores, 32-channel chunks
  v5a_fast_q8     v5a_fast with the int8 near store
  v5a_accurate    V5Engine G 8, r 32, p 48, factored far cores k = 8 (state and y), 8-channel chunks
                  (48-block drift <= 0.88% at N = 1024, b = 64; timed in steady state)
  v5a_accurate_full  the same without factoring (drift <= 0.47% after 8 exact blocks)
  v5b_c32         Level 2 (not dense-equivalent): fixed Alpert bases, r 8, hidden channels C_h = 32,
                  int8 near store, bf16 cores
"""
from __future__ import annotations

import gc
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "experiments")]
OUT = ROOT / "results" / "v5_benchmark.json"
C = 128
NS = tuple(int(x) for x in os.environ.get("EXP14_NS", "512,1024,2048,4096,8192,16384").split(","))
METHODS = ("dense_fp16", "v3_fast", "v4_fast", "v5a_fast", "v5a_fast_q8", "v5a_accurate", "v5a_accurate_full", "v5b_c32")
STACKS = tuple(x for x in os.environ.get("EXP14_STACKS", "v5a_fast_q8:2048,v5a_fast_q8:4096,v5a_fast_q8:8192,"
                                         "v4_fast:4096,v5b_c32:4096,v5b_c32:8192").split(",") if x)
GB = 2 ** 30
CACHE_MB = 1024  # the same allocator-cache cap for every method (v3 / v4 default; see exp13 for the trade-off)


def config(method):
    """(engine kind, kwargs, hidden channels, contraction chunk)."""
    import mlx.core as mx
    h, bf = mx.float16, mx.bfloat16
    if method == "v3_fast":
        return "v3", dict(rank=12, p=12, groups=1, dtype=h, cache_gb=1.0), C, 16
    if method == "v4_fast":
        return "v4", dict(rank=12, p=12, groups=1, dtype=h, core_dtype=bf, near_bits=8, cache_gb=1.0), C, 16
    if method == "v5a_fast":
        return "v5", dict(rank=12, p=12, groups=1, dtype=h, core_dtype=bf, cache_mb=CACHE_MB, contract_chunk=32), C, 32
    if method == "v5a_fast_q8":
        return "v5", dict(rank=12, p=12, groups=1, dtype=h, core_dtype=bf, near_bits=8, cache_mb=CACHE_MB, contract_chunk=32), C, 32
    if method == "v5a_accurate":  # factored cores k = 8 (state and y): drift <= 0.88% (N = 1024, b = 64)
        return "v5", dict(rank=32, p=48, groups=8, dtype=h, core_rank=8, factor_y=True, cache_mb=CACHE_MB, contract_chunk=8), C, 8
    if method == "v5a_accurate_full":  # unfactored r 32 cores: drift <= 0.47% with 8 exact blocks first
        return "v5", dict(rank=32, p=48, groups=8, dtype=h, cache_mb=CACHE_MB, contract_chunk=8), C, 8
    if method == "v5b_c32":
        return "v5b", dict(rank=8, p=8, groups=1, dtype=h, core_dtype=bf, near_bits=8, cache_mb=CACHE_MB, contract_chunk=16), 32, 16
    raise ValueError(method)


def footprint_gb(n, method):
    """Conservative estimate of the peak: near state x 3, state and y cores, per-chunk far operands,
    the skeleton cache, and 1.5 GB of fixed workspace. Nothing above 8 GB is launched."""
    from graph_families import family_a
    from planar_trimul import build_layout, leaf_plan
    g = family_a(n, 0)
    lay = build_layout(g, "dual_tree", b=64)
    far = leaf_plan(g, lay, 1.0).far.numpy()
    E, F, M, b = int((~far).sum()), int(far.sum()), lay.m, 64
    if method == "dense_fp16":
        return 4 * (n ** 2) * C * 2 / GB * 1.6
    kind, kw, Ch, cw = config(method)
    r, p = kw["rank"], kw["p"]
    nb = 1 if kw.get("near_bits", 16) == 8 else 2
    cb = 2 if kw.get("core_dtype") is not None else 4
    k = kw.get("core_rank")
    near = E * b * b * C * nb
    state_core = F * C * (2 * r * k if k else r * r) * (4 if k else cb)
    y = E * b * b * Ch * 2 + F * Ch * (2 * r * k if (k and kw.get("factor_y", True)) else r * r) * 4
    chunk = 2 * F * cw * r * r * 4 * 2 + 3 * cw * (M * r) ** 2 * 4
    skel = F * p * p * C * 2 if F * p * p * C * 2 <= 384 * 2 ** 20 else 0
    return (3 * near + state_core + y + chunk + skel) / GB + 1.5


def make_engine(method, lay, far):
    from planar_trimul.v3_engine import V3Engine
    from planar_trimul.v4_engine import V4Engine
    from planar_trimul.v5_engine import AlpertV5, V5Engine
    kind, kw, Ch, cw = config(method)
    cls = dict(v3=V3Engine, v4=V4Engine, v5=V5Engine, v5b=AlpertV5)[kind]
    return cls(lay, far, **kw), Ch


def _finite(z):
    import mlx.core as mx
    core = z.core.full() if hasattr(z.core, "full") and not isinstance(z.core, mx.array) else z.core
    near = z.near.full() if hasattr(z.near, "full") else z.near
    return bool(mx.all(mx.isfinite(core.astype(mx.float32)))) and bool(mx.all(mx.isfinite(near.astype(mx.float32))))


def worker(n, method, depth):
    import memguard
    guard = memguard.install(10.5)
    import mlx.core as mx
    from exp5_persistent_metal_bench import Source
    from exp13_roofline_probe import block_flops
    from graph_families import family_a
    from planar_trimul import build_layout, leaf_plan
    from planar_trimul.layer import TriangleStack
    from planar_trimul.persistent_h2 import BlockParams, dense_block_mlx
    mx.set_cache_limit(CACHE_MB * 2 ** 20)
    g = family_a(n, 0)
    lay = build_layout(g, "dual_tree", b=64)
    plan = leaf_plan(g, lay, 1.0)
    src = Source(g, lay)
    row = dict(n=n, method=method, depth=depth)
    if method == "dense_fp16":
        prm = BlockParams.from_torch(TriangleStack(1, C, C, seed=0).blocks[0], mx.float16)
        z = src.dense(mx.float16)
        mm = mx.array(src.real[:, None] * src.real[None, :]).astype(mx.float16)
        mx.eval(z, mm)
        rc = max(16, min(lay.n_pad, int(2 ** 28 // (lay.n_pad * C * 4 * 2))))
        ts = []
        for _ in range(2 + 6):
            mx.synchronize()
            t = time.perf_counter()
            out = dense_block_mlx(z, prm, mm, row_chunk=rc)
            mx.eval(out)
            mx.synchronize()
            ts.append((time.perf_counter() - t) * 1e3)
        assert bool(mx.all(mx.isfinite(out)))
        del out
        gc.collect()
        mx.reset_peak_memory()
        out = dense_block_mlx(z, prm, mm, row_chunk=rc)
        mx.eval(out)
        flops = 2 * n ** 3 * C + 2 * n * n * C * 6 * C  # contraction + entrywise maps
        row.update(ms=float(np.median(ts[2:])), active_peak_gb=mx.get_peak_memory() / GB, flops=flops)
    else:
        eng, Ch = make_engine(method, lay, plan.far.numpy())
        t0 = time.perf_counter()
        z = eng.compress(src.rows, C)
        mx.synchronize()
        row["compress_s"] = time.perf_counter() - t0
        if depth == 1:
            prm = BlockParams.from_torch(TriangleStack(1, C, Ch, seed=0).blocks[0], mx.float16)
            reps = 6 if n <= 2048 else (4 if n <= 8192 else 2)
            ts = []
            for _ in range(2 + reps):
                mx.synchronize()
                t = time.perf_counter()
                z = eng.block(z, prm)
                mx.eval(z.core if isinstance(z.core, mx.array) else z.core.U)
                mx.synchronize()
                ts.append((time.perf_counter() - t) * 1e3)
            assert _finite(z)
            gc.collect()
            mx.reset_peak_memory()
            z = eng.block(z, prm)
            mx.synchronize()
            assert _finite(z)
            fl = block_flops(eng, C, Ch)["total"]
            row.update(ms=float(np.median(ts[2:])), active_peak_gb=mx.get_peak_memory() / GB, flops=fl,
                       state_gb=type(eng).state_bytes(z) / GB)
        else:
            params = [BlockParams.from_torch(blk, mx.float16) for blk in TriangleStack(depth, C, Ch, seed=0).blocks]
            mx.reset_peak_memory()
            t = time.perf_counter()
            finite = True
            for prm in params:
                z = eng.block(z, prm)
                finite = finite and _finite(z)
            mx.synchronize()
            row.update(stack_s=time.perf_counter() - t, active_peak_gb=mx.get_peak_memory() / GB, finite_all=finite)
            assert finite
    row.update(cache_gb=mx.get_cache_memory() / GB, guard_max_gb=guard.max_seen_gb, finite=True,
               load=os.getloadavg()[0])
    if row.get("ms"):
        row["eff_tflops"] = row["flops"] / (row["ms"] / 1e3) / 1e12
    print("ROW " + json.dumps(row), flush=True)


def main():
    rows = json.loads(OUT.read_text()) if OUT.exists() else []
    done = {(r["n"], r["method"], r.get("depth", 1)) for r in rows}
    load = dict(uptime=subprocess.run(["uptime"], capture_output=True, text=True).stdout.strip(),
                top=subprocess.run(["ps", "-Ao", "pcpu,comm", "-r"], capture_output=True, text=True).stdout.splitlines()[1:6])
    print("machine load:", load, flush=True)
    todo = [(n, m, 1) for n in NS for m in METHODS]
    todo += [(int(x.split(":")[1]), x.split(":")[0], 48) for x in STACKS]
    for n, m, depth in todo:
        if (n, m, depth) in done or (m == "dense_fp16" and (n > 2048 or depth > 1)):
            continue
        est = footprint_gb(n, m)
        if est > 8.0:
            row = dict(n=n, method=m, depth=depth, ms=None, est_gb=est, skipped=f"estimated {est:.1f} GB > 8 GB")
        else:
            p = subprocess.run([sys.executable, __file__, "worker", str(n), m, str(depth)], capture_output=True, text=True)
            line = [x for x in p.stdout.splitlines() if x.startswith("ROW ")]
            row = json.loads(line[-1][4:]) if line else dict(
                n=n, method=m, depth=depth, ms=None, est_gb=est,
                failed=f"exit {p.returncode}: {((p.stdout + p.stderr).strip().splitlines() or [''])[-1][:160]}")
            row["est_gb"] = est
        row["machine"] = load
        rows.append(row)
        print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in row.items() if k != "machine"}, flush=True)
        OUT.write_text(json.dumps(rows, indent=1))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "worker":
        worker(int(sys.argv[2]), sys.argv[3], int(sys.argv[4]))
    else:
        main()
