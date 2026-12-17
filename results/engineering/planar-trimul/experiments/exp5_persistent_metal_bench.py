"""EXP 5: full triangle-multiplicative block on Apple MLX: dense vs v1 flat H^2 vs v2 persistent H^2.

All methods run the same gated block (LayerNorm, projections, gates, outgoing contraction, output norm,
gate, residual) with C_z = C_h = 128 on family A (dual-tree order, eta = 1).

  dense       memory-lean dense block (projections in row chunks; peak z, a, b, y + one chunk)
  v1          dense state, contraction replaced by the v1 flat H^2 MLX kernel (dense a, b, y)
  persistent  v2 compressed state: no N x N array; Metal near-field kernel; per-channel bases

Latency: median over timed runs after warm-up (N <= 1024: 10 after 3; 2048: 5 after 2;
4096 / 8192: 3 after 1), synchronized with mx.eval. Memory: mx.get_peak_memory() over one block,
minus the active memory before it, plus the resident state (dense z or the compressed state), so the
number is the full footprint of holding the pair state and running one block. Dense and v1 are run
only when their estimated footprint is below 11 GB; otherwise the analytic lower bound
4 N^2 C bytes-per-value (z, a, b, y) is reported.

Usage: python experiments/exp5_persistent_metal_bench.py [bench|stack|drift|all]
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
import mlx.core as mx  # noqa: E402
from graph_families import PairGenerator, family_a, family_b, family_c_delaunay, graph_distance  # noqa: E402
from planar_trimul import H2Config, H2Operator, build_layout, leaf_plan  # noqa: E402
from planar_trimul.layer import TriangleStack  # noqa: E402
from planar_trimul.mlx_kernels import MLXH2  # noqa: E402
from planar_trimul.persistent_h2 import BlockParams, PersistentH2, dense_block_mlx  # noqa: E402

C = 128
import os  # noqa: E402

NS = tuple(int(x) for x in os.environ.get("EXP5_NS", "256,512,1024,2048,4096,8192").split(","))
BUDGET = int(10.5 * 2 ** 30)
DENSE_FACTOR, V1_FACTOR = 7.0, 13.0  # measured footprints at N = 1024 / 2048: 6.6x and 12.3x one N^2 C tensor


CAL = [1.0]  # running max of measured / estimated persistent footprint


def persistent_estimate(n_near: int, m: int, b: int, r: int, dt) -> float:
    """Calibrated footprint model (N = 1024 measurement): 6 near-size and 7 core-size tensors, x1.6, + 1 GB."""
    near = n_near * b * b * C * nbytes(dt)
    core = m * m * C * r * r * nbytes(dt)
    return 1.6 * (6 * near + 7 * core) + 2 ** 30
OUT = ROOT / "results"


def reps_for(n):
    return (3, 10) if n <= 1024 else ((2, 5) if n <= 2048 else (1, 3))


def nbytes(dt):
    return 2 if dt == mx.float16 else 4


class Source:
    """Heat-kernel channels exp(-d_G / tau_c) with 1e-3 multiplicative noise, generated per block row."""

    def __init__(self, g, lay):
        self.lay = lay
        D = graph_distance(g)
        idx = np.where(lay.perm < g.n, lay.perm, 0)
        self.D = D[np.ix_(idx, idx)]
        self.real = (lay.perm < g.n).astype(np.float32)
        self.taus = np.linspace(1.0, 16.0, C, dtype=np.float32)

    def rows(self, u):
        b = self.lay.b
        d = self.D[u * b:(u + 1) * b]
        z = np.exp(-d[:, :, None] / self.taus) * self.real[u * b:(u + 1) * b, None, None] * self.real[None, :, None]
        rng = np.random.default_rng(u)
        return (z * (1 + 1e-3 * rng.standard_normal(z.shape).astype(np.float32))).astype(np.float32)

    def dense(self, dt):
        b = self.lay.b
        return mx.concatenate([mx.array(self.rows(u)).astype(dt) for u in range(self.lay.m)], 0)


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
    fn()
    mx.synchronize()
    return mx.get_peak_memory() - base


def bench():
    path = OUT / "exp5_bench.json"
    rows = json.loads(path.read_text()) if path.exists() else []
    done = {(r["n"], r["b"], r["dtype"], r["method"], r["rank"]) for r in rows}
    stack = TriangleStack(1, C, C, seed=0)
    for n in NS:
        g = family_a(n, 0)
        for b in (64, 32):
            if b == 32 and n > 4096:
                continue
            lay = build_layout(g, "dual_tree", b=b)
            plan = leaf_plan(g, lay, 1.0)
            src = Source(g, lay)
            warm, reps = reps_for(n)
            for dt, tag in ((mx.float32, "fp32"), (mx.float16, "fp16")):
                p = BlockParams.from_torch(stack.blocks[0], dt)
                dense_need = DENSE_FACTOR * lay.n_pad ** 2 * C * nbytes(dt)
                v1_need = V1_FACTOR * lay.n_pad ** 2 * C * nbytes(dt)
                base = dict(n=n, b=b, dtype=tag, n_pad=lay.n_pad, far_fraction=plan.far_fraction,
                            near_mean=plan.mean_near_degree, near_max=plan.near_degree,
                            dense_lower_bound_mb=4 * lay.n_pad ** 2 * C * nbytes(dt) / 2 ** 20)
                if b == 64 and (n, b, tag, "dense", 0) not in done:  # dense and v1 (state independent of b)
                    if dense_need < BUDGET:
                        z = src.dense(dt)
                        mm = mx.array(src.real[:, None] * src.real[None, :]).astype(dt)
                        mx.eval(z, mm)
                        rc = max(16, min(lay.n_pad, int(2 ** 28 // (lay.n_pad * C * 4 * nbytes(dt)))))
                        f = lambda: mx.eval(dense_block_mlx(z, p, mm, row_chunk=rc))  # noqa: E731
                        ms, q1, q3 = timed(f, warm, reps)
                        pk = peak_of(f) + z.nbytes
                        rows.append(dict(base, method="dense", rank=0, ms=ms, q1=q1, q3=q3, peak_mb=pk / 2 ** 20))
                        print(rows[-1], flush=True)
                        for r in (8, 16) if v1_need < BUDGET else ():
                            op = MLXH2(H2Operator(plan, H2Config(rank=r), "cpu"), dtype=dt)

                            def v1(z=z, op=op):
                                return mx.eval(dense_block_mlx(z, p, mm, row_chunk=rc, contract=op))
                            ms, q1, q3 = timed(v1, warm, reps)
                            pk = peak_of(v1) + z.nbytes
                            rows.append(dict(base, method="v1_flat_h2", rank=r, ms=ms, q1=q1, q3=q3, peak_mb=pk / 2 ** 20))
                            print(rows[-1], flush=True)
                        if v1_need >= BUDGET:
                            for r in (8, 16):
                                rows.append(dict(base, method="v1_flat_h2", rank=r, ms=float("nan"), peak_mb=float("nan"),
                                                 skipped=f"estimated {v1_need / 2 ** 30:.1f} GB > 10.5 GB"))
                        del z, mm
                    else:
                        for m_, r_ in (("dense", 0), ("v1_flat_h2", 8), ("v1_flat_h2", 16)):
                            need = dense_need if m_ == "dense" else v1_need
                            rows.append(dict(base, method=m_, rank=r_, ms=float("nan"), q1=float("nan"),
                                             q3=float("nan"), peak_mb=float("nan"),
                                             skipped=f"estimated {need / 2 ** 30:.1f} GB > 10.5 GB"))
                        print(rows[-1], flush=True)
                for r in (8, 16):
                    if (n, b, tag, "persistent", r) in done:
                        continue
                    est = persistent_estimate(plan.pairs.shape[0], lay.m, b, r, dt) * CAL[0]
                    if est > BUDGET:
                        rows.append(dict(base, method="persistent", rank=r, ms=float("nan"), peak_mb=float("nan"),
                                         skipped=f"estimated {est / 2 ** 30:.1f} GB > 10.5 GB"))
                        print(rows[-1], flush=True)
                        continue
                    eng = PersistentH2(lay, plan.far.numpy(), rank=r, dtype=dt)
                    t0 = time.perf_counter()
                    st = eng.compress(src.rows, C)
                    t_comp = time.perf_counter() - t0
                    f = lambda: eng.block(st, p)  # noqa: E731
                    ms, q1, q3 = timed(f, warm, reps)
                    pk = peak_of(f) + st.nbytes()
                    rows.append(dict(base, method="persistent", rank=r, ms=ms, q1=q1, q3=q3, peak_mb=pk / 2 ** 20,
                                     state_mb=st.nbytes() / 2 ** 20, compress_s=t_comp, estimate_mb=est / 2 ** 20))
                    CAL[0] = max(CAL[0], pk / (est / CAL[0]))
                    print(rows[-1], flush=True)
                    del eng, st
                    gc.collect()
                    mx.clear_cache()
            (OUT / "exp5_bench.json").write_text(json.dumps(rows, indent=1))
    return rows


def stack48():
    """Full 48-block stacks where feasible (persistent includes compress and decompress-free final state)."""
    rows = []
    stack = TriangleStack(48, C, C, seed=0)
    for n, dt, tag in ((1024, mx.float32, "fp32"), (1024, mx.float16, "fp16"), (2048, mx.float16, "fp16"),
                       (4096, mx.float16, "fp16")):
        g = family_a(n, 0)
        lay = build_layout(g, "dual_tree", b=64)
        plan = leaf_plan(g, lay, 1.0)
        src = Source(g, lay)
        params = [BlockParams.from_torch(blk, dt) for blk in stack.blocks]
        if DENSE_FACTOR * lay.n_pad ** 2 * C * nbytes(dt) < BUDGET:
            z0 = src.dense(dt)
            mm = mx.array(src.real[:, None] * src.real[None, :]).astype(dt)
            rc = max(16, min(lay.n_pad, int(2 ** 28 // (lay.n_pad * C * 4 * nbytes(dt)))))
            mx.synchronize()
            t0 = time.perf_counter()
            z = z0
            for p in params:
                z = dense_block_mlx(z, p, mm, row_chunk=rc)
                mx.eval(z)
            mx.synchronize()
            rows.append(dict(n=n, dtype=tag, method="dense", rank=0, seconds=time.perf_counter() - t0))
            print(rows[-1], flush=True)
            del z, z0
        eng = PersistentH2(lay, plan.far.numpy(), rank=16, dtype=dt)
        mx.synchronize()
        t0 = time.perf_counter()
        st = eng.compress(src.rows, C)
        t1 = time.perf_counter()
        st = eng.run(st, params)
        mx.synchronize()
        rows.append(dict(n=n, dtype=tag, method="persistent", rank=16, seconds=time.perf_counter() - t0,
                         compress_s=t1 - t0))
        print(rows[-1], flush=True)
        (OUT / "exp5_stack48.json").write_text(json.dumps(rows, indent=1))
    return rows


def drift():
    """48-block accuracy against the PyTorch float32 dense stack, three families, N = 512, C = 128."""
    rows = []
    fams = (("A_outerplanar", family_a, "dual_tree"), ("B_genus1", lambda n, s: family_b(n, s, 1), "dual_tree"),
            ("C_delaunay", family_c_delaunay, "planar_2d_spectral"))
    for name, make, order in fams:
        g = make(512, 0)
        lay = build_layout(g, order, b=32)
        plan = leaf_plan(g, lay, 1.0)
        gen = PairGenerator(g, seed=4, noise=1e-3)
        z0 = torch.stack([gen.channel(0, i) for i in range(C)], -1)
        z0 = z0 / z0.std()
        stack = TriangleStack(48, C, C, seed=0)
        zp, mask = TriangleStack.to_leaf_order(z0, lay)
        real = lay.perm < lay.n
        R = np.ix_(real, real)
        states = []
        with torch.no_grad():
            z = zp
            for blk in stack.blocks:
                z = z + blk(z, mask)
                states.append(z.numpy()[R])
        for r, dt, tag in ((8, mx.float32, "fp32"), (16, mx.float32, "fp32"), (32, mx.float32, "fp32"),
                           (16, mx.float16, "fp16")):
            eng = PersistentH2(lay, plan.far.numpy(), rank=r, dtype=dt)
            params = [BlockParams.from_torch(blk, dt) for blk in stack.blocks]
            st = eng.compress_dense(zp.numpy())
            curve = []

            def collect(l, s):
                if l in (0, 11, 23, 35, 47):
                    out = np.array(eng.decompress(s).astype(mx.float32))[R]
                    curve.append((l, float(np.linalg.norm(out - states[l]) / np.linalg.norm(states[l]))))
            eng.run(st, params, collect=collect)
            rows.append(dict(family=name, ordering=order, rank=r, dtype=tag, far_fraction=plan.far_fraction,
                             drift=curve, final=curve[-1][1]))
            print(rows[-1], flush=True)
        (OUT / "exp5_drift.json").write_text(json.dumps(rows, indent=1))
    return rows


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("drift", "all"):
        drift()
    if what in ("bench", "all"):
        bench()
    if what in ("stack", "all"):
        stack48()
