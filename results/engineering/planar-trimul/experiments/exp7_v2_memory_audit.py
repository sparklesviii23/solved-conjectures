"""EXP 7: memory audit of one v2 persistent block (fp16, r = 8, C = 128, b = 64, family A).

After every sub-step: active, cache and peak MLX memory (peak reset at the start of each sub-step,
so it is that sub-step's peak). The final decomposition splits the block peak into resident near
blocks, resident far core, bases, live intermediates (a, b, y and the contraction's projected cores),
and allocator cache.
"""
from __future__ import annotations

import gc
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "experiments")]
import mlx.core as mx  # noqa: E402
from exp5_persistent_metal_bench import Source  # noqa: E402
from graph_families import family_a  # noqa: E402
from planar_trimul import build_layout, leaf_plan  # noqa: E402
from planar_trimul.layer import TriangleStack  # noqa: E402
from planar_trimul.persistent_h2 import BlockParams, PersistentH2  # noqa: E402

GB = 2 ** 30
C = 128


def snap(log, name, t0_peak=True):
    mx.synchronize()
    rec = dict(step=name, active_gb=mx.get_active_memory() / GB, cache_gb=mx.get_cache_memory() / GB,
               peak_gb=mx.get_peak_memory() / GB)
    log.append(rec)
    print(f"{name:28s} active {rec['active_gb']:.3f}  cache {rec['cache_gb']:.3f}  peak {rec['peak_gb']:.3f}", flush=True)
    if t0_peak:
        mx.reset_peak_memory()


def audit(n):
    g = family_a(n, 0)
    lay = build_layout(g, "dual_tree", b=64)
    plan = leaf_plan(g, lay, 1.0)
    src = Source(g, lay)
    dt = mx.float16
    eng = PersistentH2(lay, plan.far.numpy(), rank=8, dtype=dt)
    p = BlockParams.from_torch(TriangleStack(1, C, C, seed=0).blocks[0], dt)
    st = eng.compress(src.rows, C)
    mx.eval(st.near, st.core)
    gc.collect()
    mx.clear_cache()
    log = []
    mx.reset_peak_memory()
    snap(log, "resident state")
    resident = dict(near_gb=st.near.nbytes / GB, core_gb=st.core.nbytes / GB, bases_gb=eng.Qz.nbytes / GB)
    a, b, Qab = eng.stage_a(st, p)
    mx.eval(a.near, a.core, b.near, b.core, Qab)
    snap(log, "stage A (a, b states)")
    inter_ab = (a.near.nbytes + a.core.nbytes + b.near.nbytes + b.core.nbytes) / GB
    y = eng.contract(a, b, Qab)
    mx.eval(y.near, y.core)
    snap(log, "stage B (contract)")
    inter_y = (y.near.nbytes + y.core.nbytes) / GB
    del a, b
    gc.collect()
    snap(log, "after del a, b")
    mx.clear_cache()
    snap(log, "after clear_cache")
    z2 = eng.stage_c(st, y, Qab, p)
    mx.eval(z2.near, z2.core)
    snap(log, "stage C")
    peak = max(r["peak_gb"] for r in log)
    stage_b = next(r for r in log if r["step"] == "stage B (contract)")
    dec = dict(peak_gb=peak, **resident, live_a_b_gb=inter_ab, live_y_gb=inter_y,
               contraction_scratch_gb=stage_b["peak_gb"] - stage_b["active_gb"],
               cache_after_block_gb=log[-1]["cache_gb"],
               raw_state_gb=sum(resident.values()))
    print("decomposition", {k: round(v, 3) for k, v in dec.items()}, flush=True)
    return dict(n=n, steps=log, decomposition=dec, n_near=eng.st.n_near, n_far=eng.n_far, m=eng.m)


if __name__ == "__main__" and len(sys.argv) == 1:
    out = [audit(n) for n in (2048, 4096)]
    (ROOT / "results" / "v3_v2_memory_audit.json").write_text(json.dumps(out, indent=1))


def audit_v3(n, r=8, p=16, G=8):
    """Same audit for the v3 block (fp16, b = 64): absolute block peak, resident state, live y."""
    from planar_trimul.v3_engine import V3Engine
    g = family_a(n, 0)
    lay = build_layout(g, "dual_tree", b=64)
    plan = leaf_plan(g, lay, 1.0)
    src = Source(g, lay)
    eng = V3Engine(lay, plan.far.numpy(), rank=r, p=p, groups=G, dtype=mx.float16)
    prm = BlockParams.from_torch(TriangleStack(1, C, C, seed=0).blocks[0], mx.float16)
    st = eng.compress(src.rows, C)
    eng.block(st, prm)
    gc.collect()
    mx.clear_cache()
    y = eng.stage_ab(st, prm)
    live = (y.near.nbytes + y.core.nbytes) / GB
    del y
    gc.collect()
    mx.clear_cache()
    mx.reset_peak_memory()
    z = eng.block(st, prm)
    mx.eval(z.near, z.core)
    rec = dict(n=n, r=r, p=p, G=G, state_gb=V3Engine.state_bytes(st) / GB, live_gb=live,
               peak_gb=mx.get_peak_memory() / GB, cache_gb=mx.get_cache_memory() / GB)
    print("v3 audit", {k: round(v, 3) if isinstance(v, float) else v for k, v in rec.items()}, flush=True)
    return rec


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "v3":
    (ROOT / "results" / "v3_memory_audit_v3.json").write_text(json.dumps([audit_v3(n) for n in (2048, 4096)], indent=1))
