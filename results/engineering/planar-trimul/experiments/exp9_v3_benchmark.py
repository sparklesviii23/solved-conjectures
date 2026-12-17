"""EXP 9: one-block and 48-block speed / memory of dense MLX, v2, v3-accurate, v3-fast and the native
skeleton block (fp16 unless noted, C = 128, b = 64, family A, dual-tree order).

Every process runs under a hard memory guard (MLX active + cache <= 10.5 GB). Latency: median of
10 (N <= 2048) or 5 (N >= 4096) synchronized runs after 2 warm-ups. Peak: mx.get_peak_memory() over
one block minus the active memory before it, plus the resident state; ``finite`` records that the
output state has no inf / NaN. v2 runs with the fp32 far cores of v3 (its original fp16 cores
overflow on these inputs; see RESULTS_V3.md).
"""
from __future__ import annotations

import gc
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "experiments")]
import memguard  # noqa: E402

GUARD = memguard.install(10.5)
import mlx.core as mx  # noqa: E402

mx.set_cache_limit(2 ** 30)
from exp5_persistent_metal_bench import Source  # noqa: E402
from graph_families import family_a  # noqa: E402
from planar_trimul import build_layout, leaf_plan  # noqa: E402
from planar_trimul.layer import TriangleStack  # noqa: E402
from planar_trimul.native_skeleton import NativeSkeleton  # noqa: E402
from planar_trimul.persistent_h2 import BlockParams, PersistentH2, dense_block_mlx  # noqa: E402
from planar_trimul.v3_engine import V3Engine  # noqa: E402

C = 128
OUT = ROOT / "results" / "v3_benchmark.json"
NS = tuple(int(x) for x in os.environ.get("EXP9_NS", "256,512,1024,2048,4096,8192").split(","))


def operating_points():
    """v3-accurate: lowest latency with drift <= 2% on all families; v3-fast: <= 5%."""
    p = ROOT / "results" / "v3_ablation.json"
    acc, fast = dict(G=8, r=16, p=24), dict(G=8, r=8, p=16)
    if p.exists():
        rows = [x for x in json.loads(p.read_text()) if x["mode"] == "bug_fiber"]
        cfgs = {}
        for x in rows:
            cfgs.setdefault((x["G"], x["r"], x["p"]), {})[x["family"]] = x
        full = {k: v for k, v in cfgs.items() if len(v) == 3}
        for tol, slot in ((0.02, "acc"), (0.05, "fast")):
            ok = [(next(iter(v.values()))["latency_ms_2048"], k) for k, v in full.items()
                  if max(x["drift"] for x in v.values()) <= tol]
            if ok:
                k = min(ok)[1]
                if slot == "acc":
                    acc = dict(G=k[0], r=k[1], p=k[2])
                else:
                    fast = dict(G=k[0], r=k[1], p=k[2])
    return acc, fast


def timed(fn, warm, reps):
    for _ in range(warm):
        fn()
    ts = []
    for _ in range(reps):
        mx.synchronize()
        t0 = time.perf_counter()
        fn()
        mx.synchronize()
        ts.append((time.perf_counter() - t0) * 1e3)
    return float(np.median(ts)), float(np.percentile(ts, 25)), float(np.percentile(ts, 75))


def peak_of(fn):
    gc.collect()
    mx.clear_cache()
    mx.synchronize()
    base = mx.get_active_memory()
    mx.reset_peak_memory()
    out = fn()
    mx.synchronize()
    return mx.get_peak_memory() - base, out


def bench():
    acc, fast = operating_points()
    rows = json.loads(OUT.read_text()) if OUT.exists() else []
    done = {(r_["n"], r_["method"]) for r_ in rows}
    prm16 = BlockParams.from_torch(TriangleStack(1, C, C, seed=0).blocks[0], mx.float16)
    prm32 = BlockParams.from_torch(TriangleStack(1, C, C, seed=0).blocks[0], mx.float32)
    for n in NS:
        g = family_a(n, 0)
        lay = build_layout(g, "dual_tree", b=64)
        plan = leaf_plan(g, lay, 1.0)
        src = Source(g, lay)
        warm, reps = (2, 10) if n <= 2048 else (2, 5)
        base = dict(n=n, n_pad=lay.n_pad, far_fraction=plan.far_fraction, dense_lower_bound_gb_fp16=4 * lay.n_pad ** 2 * C * 2 / 2 ** 30)

        def record(method, ms, q, pk, extra=None):
            row = dict(base, method=method, ms=ms, q1=q[0], q3=q[1], peak_gb=pk / 2 ** 30, guard_max_gb=GUARD.max_seen_gb,
                       **(extra or {}))
            rows.append(row)
            print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in row.items()}, flush=True)
            OUT.write_text(json.dumps(rows, indent=1))

        for tag, dt, prm, limit in (("dense_fp16", mx.float16, prm16, 2048), ("dense_fp32", mx.float32, prm32, 1024)):
            if n <= limit and (n, tag) not in done:
                z = src.dense(dt)
                mm = mx.array(src.real[:, None] * src.real[None, :]).astype(dt)
                mx.eval(z, mm)
                rc = max(16, min(lay.n_pad, int(2 ** 28 // (lay.n_pad * C * 4 * (2 if dt == mx.float16 else 4)))))
                f = lambda: mx.eval(dense_block_mlx(z, prm, mm, row_chunk=rc))  # noqa: E731
                ms, q1, q3 = timed(f, warm, reps)
                pk, _ = peak_of(f)
                record(tag, ms, (q1, q3), pk + z.nbytes)
                del z, mm
                gc.collect()
                mx.clear_cache()
        engines = []
        if n <= 4096:
            engines.append(("v2_r8", lambda: PersistentH2(lay, plan.far.numpy(), rank=8, dtype=mx.float16), "v2"))
        engines.append(("v3_accurate", lambda: V3Engine(lay, plan.far.numpy(), rank=acc["r"], p=acc["p"], groups=acc["G"],
                                                        dtype=mx.float16), "v3"))
        engines.append(("v3_fast", lambda: V3Engine(lay, plan.far.numpy(), rank=fast["r"], p=fast["p"], groups=fast["G"],
                                                    dtype=mx.float16), "v3"))
        engines.append(("native_r8", lambda: NativeSkeleton(lay, plan.far.numpy(), rank=8, p=8, groups=8,
                                                           dtype=mx.float16), "v3"))
        E, F, M = plan.pairs.shape[0], int(plan.far.sum()), lay.m
        for name, make, kind in engines:
            if (n, name) in done:
                continue
            cfg = acc if name == "v3_accurate" else (fast if name == "v3_fast" else dict(r=8))
            core = F * C * cfg["r"] ** 2 * 4
            near = E * 64 * 64 * C * 2
            est = (3 * near + (7 if kind == "v2" else 4) * core) * (1.6 if kind == "v2" else 1.0) + 1.5 * 2 ** 30
            if est > 8 * 2 ** 30:
                rows.append(dict(base, method=name, ms=float("nan"), peak_gb=float("nan"), skipped=f"estimated {est / 2 ** 30:.1f} GB > 8 GB"))
                print(rows[-1], flush=True)
                OUT.write_text(json.dumps(rows, indent=1))
                continue
            eng = make()
            t0 = time.perf_counter()
            st = eng.compress(src.rows, C)
            t_comp = time.perf_counter() - t0
            sbytes = st.nbytes() if kind == "v2" else V3Engine.state_bytes(st)
            f = lambda: eng.block(st, prm16)  # noqa: E731
            ms, q1, q3 = timed(f, warm, reps)
            pk, out = peak_of(f)
            fin = bool(mx.all(mx.isfinite(out.core))) and bool(mx.all(mx.isfinite(out.near)))
            cfg = acc if name == "v3_accurate" else (fast if name == "v3_fast" else {})
            record(name, ms, (q1, q3), pk + sbytes, dict(state_gb=sbytes / 2 ** 30, compress_s=t_comp, finite=fin,
                                                         active_after_gb=mx.get_active_memory() / 2 ** 30,
                                                         cache_gb=mx.get_cache_memory() / 2 ** 30, **cfg))
            del eng, st, out
            gc.collect()
            mx.clear_cache()
    return rows


def stacks():
    acc, fast = operating_points()
    path = ROOT / "results" / "v3_stack48.json"
    rows = json.loads(path.read_text()) if path.exists() else []
    stack = TriangleStack(48, C, C, seed=0)
    params = [BlockParams.from_torch(blk, mx.float16) for blk in stack.blocks]
    for n, name, cfg in ((2048, "v3_accurate", acc), (2048, "v3_fast", fast), (4096, "v3_fast", fast),
                         (8192, "v3_fast", fast)):
        if any(r_["n"] == n and r_["method"] == name for r_ in rows):
            continue
        g = family_a(n, 0)
        lay = build_layout(g, "dual_tree", b=64)
        plan = leaf_plan(g, lay, 1.0)
        src = Source(g, lay)
        eng = V3Engine(lay, plan.far.numpy(), rank=cfg["r"], p=cfg["p"], groups=cfg["G"], dtype=mx.float16)
        gc.collect()
        mx.clear_cache()
        mx.reset_peak_memory()
        mx.synchronize()
        t0 = time.perf_counter()
        st = eng.compress(src.rows, C)
        t1 = time.perf_counter()
        st = eng.run(st, params)
        mx.synchronize()
        rows.append(dict(n=n, method=name, seconds=time.perf_counter() - t0, compress_s=t1 - t0,
                         peak_gb=mx.get_peak_memory() / 2 ** 30, guard_max_gb=GUARD.max_seen_gb,
                         finite=bool(mx.all(mx.isfinite(st.core))), **cfg))
        print(rows[-1], flush=True)
        path.write_text(json.dumps(rows, indent=1))
        del eng, st
        gc.collect()
        mx.clear_cache()


def breakdown():
    """Stage times (ms) of v2 and v3-fast at N = 2048 and 4096."""
    acc, fast = operating_points()
    out = []
    prm = BlockParams.from_torch(TriangleStack(1, C, C, seed=0).blocks[0], mx.float16)

    def T(f, n=3):
        f()
        mx.synchronize()
        ts = []
        for _ in range(n):
            t0 = time.perf_counter()
            f()
            mx.synchronize()
            ts.append(time.perf_counter() - t0)
        return float(np.median(ts) * 1e3)

    for n in (2048, 4096):
        g = family_a(n, 0)
        lay = build_layout(g, "dual_tree", b=64)
        plan = leaf_plan(g, lay, 1.0)
        src = Source(g, lay)
        v2 = PersistentH2(lay, plan.far.numpy(), rank=8, dtype=mx.float16)
        st2 = v2.compress(src.rows, C)
        ab = {}

        def sa():
            a, b, Q = v2.stage_a(st2, prm)
            mx.eval(a.near, a.core, b.near, b.core)
            ab["v"] = (a, b, Q)
        row2 = dict(n=n, method="v2_r8", stage_a_ms=T(sa))
        a, b, Q = ab["v"]
        row2["contract_ms"] = T(lambda: mx.eval(*(lambda y: (y.near, y.core))(v2.contract(a, b, Q))))
        y = v2.contract(a, b, Q)
        mx.eval(y.near, y.core)
        row2["stage_c_ms"] = T(lambda: v2.stage_c(st2, y, Q, prm))
        out.append(row2)
        print(row2, flush=True)
        del v2, st2, a, b, y, ab
        gc.collect()
        mx.clear_cache()
        v3 = V3Engine(lay, plan.far.numpy(), rank=fast["r"], p=fast["p"], groups=fast["G"], dtype=mx.float16)
        st3 = v3.compress(src.rows, C)
        v3.block(st3, prm)
        row3 = dict(n=n, method="v3_fast", **fast)
        row3["fiber_bases_ms"] = T(lambda: v3._fiber_bases(st3, lambda X, _: v3.base._ab_entries(X, prm)))
        row3["stage_ab_ms"] = T(lambda: v3.stage_ab(st3, prm))
        y3 = v3.stage_ab(st3, prm)
        row3["stage_c_ms"] = T(lambda: v3.stage_c(st3, y3, prm))
        w = v3._group_params(prm, 0, C // fast["G"])
        row3["near_ab_ms_all_groups"] = T(lambda: [mx.eval(*v3._ab_group(st3.near, prm, w, v3.base.near_mask))
                                                   for _ in range(fast["G"])])
        an, bn = v3._ab_group(st3.near, prm, w, v3.base.near_mask)
        row3["near_t1_metal_ms_one_group"] = T(lambda: mx.eval(v3.base._near_t1(an.transpose(0, 3, 1, 2), bn.transpose(0, 3, 1, 2))))
        out.append(row3)
        print(row3, flush=True)
        del v3, st3, y3
        gc.collect()
        mx.clear_cache()
    (ROOT / "results" / "v3_breakdown.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("bench", "all"):
        bench()
    if what in ("breakdown", "all"):
        breakdown()
    if what in ("stack", "all"):
        stacks()
    print("guard max GB", GUARD.max_seen_gb)
