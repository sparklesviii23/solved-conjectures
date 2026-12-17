"""EXP 2: contraction error vs rank r, block size b and admissibility eta.

Mixed generator (heat / yukawa / attn, 12 channels, noise 1e-3), N = 1024, families A, B
(genus 1) and C (Delaunay). Errors of Y = A B^T against the exact float64 product:

  rel_fro  = ||Y - Y*||_F / ||Y*||_F                 (all channels)
  rel_spec = max_c ||Y_c - Y*_c||_2 / ||Y*_c||_2     (40 power iterations per channel)

Also recorded: far fraction and the leading-order FLOP ratio h2 / dense. Extra sweeps:
sketch kind, basis (svd vs qr), one power iteration, and the hierarchical variants.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "experiments")]
from graph_families import FAMILIES, PairGenerator  # noqa: E402
from planar_trimul import (ORDERINGS, H2Config, H2Operator, build_layout, dense_trimul, flop_model,  # noqa: E402
                           leaf_plan, rel_fro, tree_partition)
from planar_trimul.htree_trimul import htree_hh_trimul_permuted, htree_trimul_permuted  # noqa: E402

N = 1024
RANKS = (2, 4, 8, 16, 32)
ETAS = (0.8, 1.0, 1.5, 2.0)


def spec_norm(X: torch.Tensor, iters: int = 40) -> torch.Tensor:
    g = torch.Generator().manual_seed(0)
    v = torch.randn(X.shape[0], X.shape[-1], 1, generator=g, dtype=X.dtype)
    for _ in range(iters):
        v = X.transpose(-1, -2) @ (X @ v)
        v = v / v.norm(dim=1, keepdim=True)
    return (X @ v).norm(dim=1).squeeze(-1)


def rel_spec(Y, ref):
    return float((spec_norm(Y - ref) / spec_norm(ref)).max())


def main():
    torch.set_num_threads(8)
    rows = []
    for fam in ("A_outerplanar", "B_genus1", "C_delaunay"):
        g = FAMILIES[fam](N, 0)
        A, Bm = PairGenerator(g, seed=2, noise=1e-3).chunk(0, 12, dtype=torch.float64)
        for o in ORDERINGS:
            for b in (32, 64):
                lay = build_layout(g, o, b=b, pow2_leaves=True)
                Ap, Bp = lay.permute(A), lay.permute(Bm)
                ref = dense_trimul(Ap, Bp)
                for eta in ETAS:
                    plan = leaf_plan(g, lay, eta=eta)
                    for r in RANKS:
                        if r > b:
                            continue
                        op = H2Operator(plan, H2Config(rank=r), "cpu", torch.float64)
                        with torch.no_grad():
                            Y = op(Ap, Bp)
                        fl = flop_model(lay.n_pad, b, op.r, op.s, plan.far_fraction, plan.mean_near_degree)
                        rows.append(dict(sweep="main", family=fam, ordering=o, b=b, eta=eta, rank=r,
                                         far_fraction=plan.far_fraction, rel_fro=rel_fro(Y, ref),
                                         rel_spec=rel_spec(Y, ref), flop_ratio=fl["h2_total"] / fl["dense"]))
                    print(fam, o, b, eta, [f"{x['rel_fro']:.1e}" for x in rows[-len([r for r in RANKS if r <= b]):]],
                          "far %.2f" % plan.far_fraction, flush=True)
        # variants on the primary ordering
        lay = build_layout(g, "planar_2d_spectral", b=64, pow2_leaves=True)
        Ap, Bp = lay.permute(A), lay.permute(Bm)
        ref = dense_trimul(Ap, Bp)
        plan = leaf_plan(g, lay, eta=1.0)
        for r in (4, 8, 16):
            for sk in ("gaussian", "rademacher", "srht"):
                for basis in ("svd", "qr"):
                    for q in (0, 1):
                        op = H2Operator(plan, H2Config(rank=r, sketch=sk, basis=basis, power_iters=q), "cpu", torch.float64)
                        with torch.no_grad():
                            Y = op(Ap, Bp)
                        rows.append(dict(sweep="variant", family=fam, ordering="planar_2d_spectral", b=64, eta=1.0,
                                         rank=r, sketch=sk, basis=basis, power_iters=q, rel_fro=rel_fro(Y, ref)))
        for o in ("planar_2d_spectral", "linear_1d"):
            lay = build_layout(g, o, b=32, pow2_leaves=True)
            Ap, Bp = lay.permute(A), lay.permute(Bm)
            ref = dense_trimul(Ap, Bp)
            part = tree_partition(g, lay, eta=1.0)
            for r in RANKS:
                with torch.no_grad():
                    Yh = htree_trimul_permuted(Ap, Bp, part, r)
                    Yhh = htree_hh_trimul_permuted(Ap, Bp, part, r)
                for mode, Y in (("htree_h_dense", Yh), ("htree_hh", Yhh)):
                    rows.append(dict(sweep=mode, family=fam, ordering=o, b=32, eta=1.0, rank=r,
                                     rel_fro=rel_fro(Y, ref), rel_spec=rel_spec(Y, ref),
                                     tree_blocks=part.block_count(), tree_csp=part.sparsity_constant()))
            print(fam, o, "htree", [f"{x['rel_fro']:.1e}" for x in rows[-2 * len(RANKS):]], flush=True)
    (ROOT / "results" / "exp2_accuracy_vs_rank.json").write_text(json.dumps(rows, indent=1))


if __name__ == "__main__":
    main()
