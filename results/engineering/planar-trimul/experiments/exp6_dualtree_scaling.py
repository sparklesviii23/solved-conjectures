"""EXP 6: dual-tree partition vs 2D spectral vs 1D index on families A and B.

Per N in {256, ..., 8192} (b = 32 for the tree, b = 64 for the flat plan, eta = 1):
  * flat plan: far fraction, max / mean near degree
  * hierarchical tree: block count, sparsity constant C_sp
  * hierarchical A_H B^T wall clock (CPU, C = 2, r = 8, dense output)
  * formatted H x H operation count (r = 8, up to N = 4096)
Accuracy at N = 1024 (12 mixed channels, b = 64, eta = 1, r in {4, 8, 16}) for the three orders
and the dual tree with leaf fill 0.75.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "experiments")]
from graph_families import PairGenerator, family_a, family_b  # noqa: E402
from planar_trimul import H2Config, H2Operator, build_layout, dense_trimul, leaf_plan, rel_fro, tree_partition  # noqa: E402
from planar_trimul.htree_trimul import FLOPS, HMatrix, hh_product, htree_trimul_permuted  # noqa: E402
from planar_trimul.planar_layout import dual_tree_layout  # noqa: E402

NS = (256, 512, 1024, 2048, 4096, 8192)
ORDERS = ("planar_2d_spectral", "linear_1d", "dual_tree")


def wall(fn, reps=3):
    with torch.no_grad():
        fn()
        ts = []
        for _ in range(reps):
            t0 = time.perf_counter()
            fn()
            ts.append(time.perf_counter() - t0)
    return float(np.median(ts))


def slope(ns, ys, lo=None):
    ns, ys = np.asarray(ns, float), np.asarray(ys, float)
    keep = (ns >= (lo or 0)) & np.isfinite(ys)
    return float(np.polyfit(np.log(ns[keep]), np.log(ys[keep]), 1)[0])


def main():
    torch.set_num_threads(8)
    rows = []
    for fam, make in (("A_outerplanar", family_a), ("B_genus2", lambda n, s: family_b(n, s, 2))):
        for n in NS:
            g = make(n, 0)
            for o in ORDERS:
                lay64 = build_layout(g, o, b=64)
                plan = leaf_plan(g, lay64, eta=1.0)
                lay = build_layout(g, o, b=32, pow2_leaves=True)
                part = tree_partition(g, lay, eta=1.0)
                row = dict(family=fam, n=n, ordering=o, far_fraction=plan.far_fraction,
                           near_max=plan.near_degree, near_mean=plan.mean_near_degree,
                           tree_blocks=part.block_count(), tree_csp=part.sparsity_constant())
                gen = torch.Generator().manual_seed(n)
                A = torch.randn(2, lay.n_pad, lay.n_pad, generator=gen)
                B = torch.randn(2, lay.n_pad, lay.n_pad, generator=gen)
                row["htree_s"] = wall(lambda: htree_trimul_permuted(A, B, part, 8))
                if n <= 4096:
                    HA = HMatrix.from_dense(A[:1], part, 8)
                    HB = HMatrix.from_dense(B[:1], part, 8)
                    FLOPS["count"] = 0
                    t0 = time.perf_counter()
                    with torch.no_grad():
                        hh_product(HA, HB, 8)
                    row["hh_flops"] = FLOPS["count"]
                    row["hh_s"] = time.perf_counter() - t0
                rows.append(row)
                print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()}, flush=True)
    summary = {}
    for fam in ("A_outerplanar", "B_genus2"):
        for o in ORDERS:
            sel = sorted([r for r in rows if r["family"] == fam and r["ordering"] == o], key=lambda r: r["n"])
            ns = [r["n"] for r in sel]
            summary[f"{fam}/{o}"] = dict(
                htree_wall_slope_512_8192=slope(ns, [r["htree_s"] for r in sel], 512),
                htree_wall_slope_2048_8192=slope(ns, [r["htree_s"] for r in sel], 2048),
                hh_flop_slope_512_4096=slope([r["n"] for r in sel if "hh_flops" in r],
                                             [r["hh_flops"] for r in sel if "hh_flops" in r], 512),
                blocks_slope=slope(ns, [r["tree_blocks"] for r in sel], 512),
                csp=[r["tree_csp"] for r in sel], near_max=[r["near_max"] for r in sel])
            print(fam, o, summary[f"{fam}/{o}"], flush=True)
    acc = []
    for fam, make in (("A_outerplanar", family_a), ("B_genus1", lambda n, s: family_b(n, s, 1))):
        g = make(1024, 0)
        A, Bm = PairGenerator(g, seed=2, noise=1e-3).chunk(0, 12, dtype=torch.float64)
        lays = {o: build_layout(g, o, b=64) for o in ORDERS}
        lays["dual_tree_fill0.75"] = dual_tree_layout(g, 64, fill=0.75)
        for name, lay in lays.items():
            Ap, Bp = lay.permute(A), lay.permute(Bm)
            ref = dense_trimul(Ap, Bp)
            plan = leaf_plan(g, lay, 1.0)
            errs = {}
            for r in (4, 8, 16):
                with torch.no_grad():
                    errs[r] = rel_fro(H2Operator(plan, H2Config(rank=r), "cpu", torch.float64)(Ap, Bp), ref)
            acc.append(dict(family=fam, layout=name, n_pad=lay.n_pad, far_fraction=plan.far_fraction,
                            near_max=plan.near_degree, near_mean=plan.mean_near_degree, rel_fro=errs))
            print(acc[-1], flush=True)
    (ROOT / "results" / "exp6_dualtree_scaling.json").write_text(json.dumps(dict(rows=rows, summary=summary,
                                                                                  accuracy=acc), indent=1))


if __name__ == "__main__":
    main()
