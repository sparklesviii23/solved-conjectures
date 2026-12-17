"""EXP 8: 48-block drift Pareto frontier of v3 over (G, r, p, refresh mode) and three families.

Drift: N = 512, C = 128, 48 blocks, against the PyTorch float32 dense stack (relative Frobenius error
of the final state on real entries). Latency: one block at N = 2048, fp16, C = 128, family A
(median of 5 after 2 warm-ups), so that the cost is measured where the method matters.

Design (reduced factorial, every run listed in the JSON):
  grid      family A, refresh "bug_fiber": G in {1, 4, 8, 16} x r in {8, 12, 16} x p in {r, 1.5 r, 2 r}
  modes     G = 8, (r, p) in {(8, 12), (16, 24)}, refresh in {static_basis, bug_fiber, bug_every_2,
            hybrid_exact_4}, families A, B, C
  verify    the Pareto candidates of the grid on families B and C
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
import memguard  # noqa: E402

GUARD = memguard.install(10.5)
import mlx.core as mx  # noqa: E402
from exp5_persistent_metal_bench import Source  # noqa: E402
from graph_families import PairGenerator, family_a, family_b, family_c_delaunay  # noqa: E402
from planar_trimul import build_layout, leaf_plan  # noqa: E402
from planar_trimul.grouped_h2 import lift  # noqa: E402
from planar_trimul.layer import TriangleStack  # noqa: E402
from planar_trimul.persistent_h2 import BlockParams, H2State  # noqa: E402
from planar_trimul.v3_engine import V3Engine  # noqa: E402

C = 128
OUT = ROOT / "results" / "v3_ablation.json"
FAMS = {"A_outerplanar": (family_a, "dual_tree"), "B_genus1": (lambda n, s: family_b(n, s, 1), "dual_tree"),
        "C_delaunay": (family_c_delaunay, "planar_2d_spectral")}
_REF = {}


def reference(fam):
    if fam not in _REF:
        make, order = FAMS[fam]
        g = make(512, 0)
        lay = build_layout(g, order, b=32)
        plan = leaf_plan(g, lay, 1.0)
        gen = PairGenerator(g, seed=4, noise=1e-3)
        z0 = torch.stack([gen.channel(0, i) for i in range(C)], -1)
        z0 = z0 / z0.std()
        stack = TriangleStack(48, C, C, seed=0)
        zp, mask = TriangleStack.to_leaf_order(z0, lay)
        with torch.no_grad():
            ref = stack(zp, mask).numpy()
        real = lay.perm < lay.n
        _REF[fam] = (lay, plan, stack, zp, ref, np.ix_(real, real))
    return _REF[fam]


def hybrid_switch(eng_full: V3Engine, st_full: H2State, eng: V3Engine) -> H2State:
    """Convert a full-rank (r = b, identity bases) state into a rank-r state of ``eng``: the far cores
    of the full engine are the blocks themselves, so this is a compression from dense blocks."""
    far_pairs = eng.base.st.far_pairs
    blocks = st_full.core  # [F, C, b, b] in identity bases = the blocks
    M, b, G = eng.m, eng.b, eng.G
    from planar_trimul.grouped_h2 import fiber_gram
    from planar_trimul.dlra_bug import basis_from_gram_rr
    X = blocks.transpose(0, 2, 3, 1)  # [F, b, b, C]
    gram = mx.zeros((G, M, b, b))
    gram = gram.at[:, mx.array(far_pairs[:, 0].astype(np.int32))].add(fiber_gram(X, G).transpose(1, 0, 2, 3))
    gram = gram.at[:, mx.array(far_pairs[:, 1].astype(np.int32))].add(fiber_gram(X, G, True).transpose(1, 0, 2, 3))
    eng.Qz = basis_from_gram_rr(gram, eng.real, eng.r)
    eng.sk_z = eng._skeleton(eng.Qz)
    Q32 = eng._mx(eng.Qz, mx.float32)
    core = lift(X.astype(mx.float32), eng._sel(Q32, far_pairs[:, 0]).swapaxes(-1, -2),
                eng._sel(Q32, far_pairs[:, 1]).swapaxes(-1, -2))
    return H2State(st_full.near, core)


def drift(fam, G, r, p, mode):
    lay, plan, stack, zp, ref, R = reference(fam)
    params = [BlockParams.from_torch(blk) for blk in stack.blocks]
    t0 = time.perf_counter()
    if mode == "hybrid_exact_4":
        full = V3Engine(lay, plan.far.numpy(), rank=lay.b, p=lay.b, groups=G)
        st = full.run(full.compress_dense(zp.numpy()), params[:4])
        eng = V3Engine(lay, plan.far.numpy(), rank=r, p=p, groups=G)
        st = eng.run(hybrid_switch(full, st, eng), params[4:])
    else:
        refresh = {"bug_every_2": "bug_every_k"}.get(mode, mode)
        eng = V3Engine(lay, plan.far.numpy(), rank=r, p=p, groups=G, refresh=refresh, every=2)
        st = eng.run(eng.compress_dense(zp.numpy()), params)
    out = np.array(eng.decompress(st).astype(mx.float32))
    err = float(np.linalg.norm(out[R] - ref[R]) / np.linalg.norm(ref[R]))
    kap = [d["kappa_max"] for d in eng.diag]
    return dict(drift=err, seconds_512=time.perf_counter() - t0, kappa_max=float(np.max(kap)) if kap else 1.0,
                kappa_median=float(np.median([d["kappa_med"] for d in eng.diag])) if kap else 1.0,
                guard_added=int(sum(d["guard"] for d in eng.diag)), p_eff=int(eng.diag[-1]["p_eff"]) if eng.diag else p)


_LAT = {}


def latency(G, r, p, mode):
    key = (G, r, p, mode)
    if key in _LAT:
        return _LAT[key]
    n = 2048
    g = family_a(n, 0)
    lay = build_layout(g, "dual_tree", b=64)
    plan = leaf_plan(g, lay, 1.0)
    src = latency.src.get(n) or Source(g, lay)
    latency.src[n] = src
    refresh = {"bug_every_2": "bug_every_k", "hybrid_exact_4": "bug_fiber"}.get(mode, mode)
    eng = V3Engine(lay, plan.far.numpy(), rank=r, p=p, groups=G, dtype=mx.float16, refresh=refresh, every=2)
    st = eng.compress(src.rows, C)
    prm = BlockParams.from_torch(TriangleStack(1, C, C, seed=0).blocks[0], mx.float16)
    for _ in range(2):
        eng.block(st, prm)
    ts = []
    for _ in range(5):
        mx.synchronize()
        t0 = time.perf_counter()
        eng.block(st, prm)
        mx.synchronize()
        ts.append(time.perf_counter() - t0)
    ms = float(np.median(ts) * 1e3)
    if mode == "hybrid_exact_4":  # 4 exact blocks (r = p = b) + 44 v3 blocks, per-block average
        full = latency(G, 64, 64, "bug_fiber")
        ms = (4 * full + 44 * ms) / 48
    _LAT[key] = ms
    del eng, st
    gc.collect()
    mx.clear_cache()
    return ms


latency.src = {}


def main():
    rows = json.loads(OUT.read_text()) if OUT.exists() else []
    done = {(r_["family"], r_["G"], r_["r"], r_["p"], r_["mode"]) for r_ in rows}

    def run(fam, G, r, p, mode, design):
        if (fam, G, r, p, mode) in done:
            return
        d = drift(fam, G, r, p, mode)
        row = dict(family=fam, G=G, r=r, p=p, mode=mode, design=design, latency_ms_2048=latency(G, r, p, mode), **d)
        rows.append(row)
        done.add((fam, G, r, p, mode))
        print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()}, flush=True)
        OUT.write_text(json.dumps(rows, indent=1))

    for G in (1, 4, 8, 16):
        for r in (8, 12, 16):
            for p in sorted({r, int(1.5 * r), 2 * r}):
                run("A_outerplanar", G, r, min(p, 32), "bug_fiber", "grid")
    for fam in FAMS:
        for r, p in ((8, 12), (16, 24)):
            for mode in ("static_basis", "bug_fiber", "bug_every_2", "hybrid_exact_4"):
                run(fam, 8, r, p, mode, "modes")
    grid = [x for x in rows if x["design"] == "grid"]
    pareto = []
    for x in sorted(grid, key=lambda x: x["latency_ms_2048"]):
        if not pareto or x["drift"] < pareto[-1]["drift"]:
            pareto.append(x)
    for x in pareto:
        for fam in ("B_genus1", "C_delaunay"):
            run(fam, x["G"], x["r"], x["p"], "bug_fiber", "verify")
    print("max memory seen (GB)", GUARD.max_seen_gb)


if __name__ == "__main__":
    main()
