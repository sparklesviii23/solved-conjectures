"""EXP 12 (v4): latency and peak memory of one block, family A (dual tree, b = 64, C = 128, fp16 entries).

Every (N, method) point runs in its own subprocess under the 10.5 GB watchdog, so a guard stop is
recorded as such instead of ending the sweep. Engines run chained blocks (a block consumes its input
state): 2 warm-up blocks, then ``reps`` timed blocks; the reported latency is the median. Peak memory is
the absolute MLX peak (state + parameters + workspace) over one block after ``clear_cache``. Every
output is checked with ``mx.all(mx.isfinite(...))``.

Methods
  dense_fp16      dense gated block (row-chunked MLX), N <= 2048
  v3_fast         V3Engine G 1, r 12, p 12 (48-block drift <= 3.9 %, N = 512, b = 32)
  v4a_fast        V4Engine G 1, r 12, p 12, simdgroup near kernel, bf16 cores, int8 near store
  v4a_accurate    V4Engine G 8, r 32, p 48 (after 8 exact blocks: drift <= 0.47 % at N = 1024, b = 64)
  v4c_r8 / r16    AlpertNative G 1, fixed Legendre bases, bf16 cores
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
OUT = ROOT / "results" / "v4_benchmark.json"
C = 128
NS = tuple(int(x) for x in os.environ.get("EXP12_NS", "512,1024,2048,4096,8192,16384").split(","))
METHODS = ("dense_fp16", "v3_fast", "v4a_fast", "v4a_accurate", "v4c_r8", "v4c_r16")


def make_engine(method, lay, far):
    import mlx.core as mx
    from planar_trimul.alpert_native import AlpertNative
    from planar_trimul.v3_engine import V3Engine
    from planar_trimul.v4_engine import V4Engine
    h = mx.float16
    if method == "v3_fast":
        return V3Engine(lay, far, rank=12, p=12, groups=1, dtype=h)
    if method == "v4a_fast":
        return V4Engine(lay, far, rank=12, p=12, groups=1, dtype=h, core_dtype=mx.bfloat16, near_bits=8)
    if method == "v4a_accurate":
        return V4Engine(lay, far, rank=32, p=48, groups=8, dtype=h)
    if method.startswith("v4c_r"):
        r = int(method[5:])
        return AlpertNative(lay, far, rank=r, p=r, groups=1, dtype=h, core_dtype=mx.bfloat16)
    raise ValueError(method)


RANK = {"v3_fast": 12, "v4a_fast": 12, "v4a_accurate": 32, "v4c_r8": 8, "v4c_r16": 16}


def footprint_gb(n, method):
    """Conservative pre-launch estimate: 3 x near (fp16) + 4 x far cores (fp32) + 1.5 GB. A single
    allocation larger than the remaining headroom cannot be stopped by a sampling watchdog, so any point
    above 8 GB is not launched (v4a_accurate at N = 8192 was launched without this check: see RESULTS_V4)."""
    from graph_families import family_a
    from planar_trimul import build_layout, leaf_plan
    if method == "dense_fp16":
        return 0.0
    g = family_a(n, 0)
    lay = build_layout(g, "dual_tree", b=64)
    far = leaf_plan(g, lay, 1.0).far.numpy()
    E, F = int((~far).sum()), int(far.sum())
    near16 = E * 64 * 64 * C * 2
    core32 = F * C * RANK[method] ** 2 * 4
    return (3 * near16 + 4 * core32) / 2 ** 30 + 1.5


def worker(n, method):
    import memguard
    guard = memguard.install(10.5)
    import mlx.core as mx
    from exp5_persistent_metal_bench import Source
    from graph_families import family_a
    from planar_trimul import build_layout, leaf_plan
    from planar_trimul.layer import TriangleStack
    from planar_trimul.persistent_h2 import BlockParams, dense_block_mlx
    mx.set_cache_limit(1 << 30)
    g = family_a(n, 0)
    lay = build_layout(g, "dual_tree", b=64)
    plan = leaf_plan(g, lay, 1.0)
    src = Source(g, lay)
    prm = BlockParams.from_torch(TriangleStack(1, C, C, seed=0).blocks[0], mx.float16)
    reps = 8 if n <= 2048 else (4 if n <= 8192 else 2)
    row = dict(n=n, method=method, far_fraction=float(plan.far_fraction))
    if method == "dense_fp16":
        z = src.dense(mx.float16)
        mm = mx.array(src.real[:, None] * src.real[None, :]).astype(mx.float16)
        mx.eval(z, mm)
        rc = max(16, min(lay.n_pad, int(2 ** 28 // (lay.n_pad * C * 4 * 2))))
        f = lambda: dense_block_mlx(z, prm, mm, row_chunk=rc)  # noqa: E731
        ts = []
        for i in range(2 + reps):
            mx.synchronize()
            t = time.perf_counter()
            out = f()
            mx.eval(out)
            mx.synchronize()
            ts.append((time.perf_counter() - t) * 1e3)
        assert bool(mx.all(mx.isfinite(out)))
        del out
        gc.collect()
        mx.clear_cache()
        mx.reset_peak_memory()
        out = f()
        mx.eval(out)
        row.update(ms=float(np.median(ts[2:])), peak_gb=mx.get_peak_memory() / 2 ** 30, state_gb=z.nbytes / 2 ** 30)
    else:
        eng = make_engine(method, lay, plan.far.numpy())
        z = eng.compress(src.rows, C)
        ts = []
        for i in range(2 + reps):
            mx.synchronize()
            t = time.perf_counter()
            z = eng.block(z, prm)
            mx.eval(z.core)
            mx.synchronize()
            ts.append((time.perf_counter() - t) * 1e3)
        assert bool(mx.all(mx.isfinite(z.core)))
        near = z.near.full() if hasattr(z.near, "full") else z.near
        assert bool(mx.all(mx.isfinite(near.astype(mx.float32))))
        del near
        gc.collect()
        mx.clear_cache()
        mx.reset_peak_memory()
        z = eng.block(z, prm)
        mx.eval(z.core)
        assert bool(mx.all(mx.isfinite(z.core)))
        row.update(ms=float(np.median(ts[2:])), peak_gb=mx.get_peak_memory() / 2 ** 30,
                   state_gb=type(eng).state_bytes(z) / 2 ** 30)
    row.update(guard_max_gb=guard.max_seen_gb, finite=True, load=os.getloadavg()[0])
    print("ROW " + json.dumps(row), flush=True)


def main():
    rows = json.loads(OUT.read_text()) if OUT.exists() else []
    done = {(r["n"], r["method"]) for r in rows}
    for n in NS:
        for m in METHODS:
            if (n, m) in done or (m == "dense_fp16" and n > 2048) or (m == "v3_fast" and n > 8192):
                continue
            est = footprint_gb(n, m)
            if est > 8.0:
                row = dict(n=n, method=m, ms=None, peak_gb=None, est_gb=est, skipped=f"estimated {est:.1f} GB > 8 GB")
                rows.append(row)
                print(row, flush=True)
                OUT.write_text(json.dumps(rows, indent=1))
                continue
            p = subprocess.run([sys.executable, __file__, "worker", str(n), m], capture_output=True, text=True)
            line = [l for l in p.stdout.splitlines() if l.startswith("ROW ")]
            if line:
                row = json.loads(line[-1][4:])
            else:
                tail = (p.stdout + p.stderr).strip().splitlines()[-1:] or [""]
                row = dict(n=n, method=m, ms=None, peak_gb=None, failed=f"exit {p.returncode}: {tail[0][:160]}")
            rows.append(row)
            print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in row.items()}, flush=True)
            OUT.write_text(json.dumps(rows, indent=1))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "worker":
        worker(int(sys.argv[2]), sys.argv[3])
    else:
        main()
