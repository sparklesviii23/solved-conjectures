"""EXP 1: singular-value decay of off-diagonal blocks under the three orderings.

For every family (N = 1024, b = 64) and generator kind (heat, yukawa, attn; 4 channels each,
noise 1e-3) and each ordering we report, on A (B is generated the same way):

* offdiag_energy[r]: fraction of the energy of all non-adjacent off-diagonal blocks
  (|u - v| > 1 in leaf index, same block set for every ordering) captured by the best
  rank-r approximation of each block separately.
* far_block_energy[r]: the same on the ordering's own far field (strong admissibility,
  eta = 1, with the mandatory edge override).
* far_row_energy[r]: energy of A_far captured by one rank-r basis per block row (the
  shared cluster basis the H^2 scheme uses).
* far_fraction: share of the M^2 blocks that are far (compressible).
* mean_decay: mean sigma_k / sigma_1 over the non-adjacent off-diagonal blocks.
* offdiag_tail / far_row_tail: 1 - E_k for k = 1..b, energy aggregated over all blocks (rows).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "experiments")]
from graph_families import FAMILIES, PairGenerator  # noqa: E402
from planar_trimul import ORDERINGS, build_layout, leaf_plan  # noqa: E402

N, B, RS = 1024, 64, (4, 8, 16, 32)
KINDS = ("heat", "yukawa", "attn")


def energy_at(sv: torch.Tensor, rs) -> dict:
    """sv: [..., b] singular values of a set of blocks -> captured energy fraction at each r."""
    e = sv.double() ** 2
    tot = e.sum()
    return {r: float(e[..., :r].sum() / tot) if tot > 0 else float("nan") for r in rs}


def audit(A: torch.Tensor, lay, plan) -> dict:
    C, n, _ = A.shape
    M, b = lay.m, lay.b
    blk = A.view(C, M, b, M, b).permute(0, 1, 3, 2, 4)  # [C, u, v, b, b]
    uu, vv = np.meshgrid(np.arange(M), np.arange(M), indexing="ij")
    off = torch.as_tensor(np.abs(uu - vv) > 1)
    sv_off = torch.linalg.svdvals(blk[:, off])  # [C, n_off, b]
    far = plan.far
    out = dict(far_fraction=plan.far_fraction, mean_near_degree=plan.mean_near_degree,
               offdiag_energy=energy_at(sv_off, RS))
    s1 = sv_off[..., :1].clamp_min(1e-30)
    out["mean_decay"] = (sv_off / s1).mean((0, 1)).tolist()
    e = (sv_off.double() ** 2).sum((0, 1))
    out["offdiag_tail"] = (1 - e.cumsum(0) / e.sum()).clamp_min(0).tolist()  # 1 - E_k, k = 1..b
    if far.any():
        sv_far = torch.linalg.svdvals(blk[:, far])
        out["far_block_energy"] = energy_at(sv_far, RS)
        Afar = (blk * far[None, :, :, None, None]).permute(0, 1, 3, 2, 4).reshape(C, M, b, n)
        sv_row = torch.linalg.svdvals(Afar)  # [C, M, b]
        out["far_row_energy"] = energy_at(sv_row, RS)
        out["far_decay"] = (sv_far / sv_far[..., :1].clamp_min(1e-30)).mean((0, 1)).tolist()
        e = (sv_row.double() ** 2).sum((0, 1))
        out["far_row_tail"] = (1 - e.cumsum(0) / e.sum()).clamp_min(0).tolist()
    else:
        out["far_block_energy"] = out["far_row_energy"] = {r: float("nan") for r in RS}
        out["far_decay"] = [float("nan")] * b
    return out


def main():
    torch.set_num_threads(8)
    results = []
    for fam, make in FAMILIES.items():
        g = make(N, 0)
        gen = PairGenerator(g, seed=1, noise=1e-3)
        lays = {o: build_layout(g, o, b=B) for o in ORDERINGS}
        plans = {o: leaf_plan(g, lays[o], eta=1.0) for o in ORDERINGS}
        for kind in KINDS:
            gen.kinds = (kind,)
            A, _ = gen.chunk(0, 4)
            for o in ORDERINGS:
                row = dict(family=fam, kind=kind, ordering=o, **audit(lays[o].permute(A), lays[o], plans[o]))
                results.append(row)
                print(fam, kind, o, "far %.3f" % row["far_fraction"],
                      "offdiag E8 %.4f E16 %.4f" % (row["offdiag_energy"][8], row["offdiag_energy"][16]),
                      "farrow E8 %.4f E16 %.4f" % (row["far_row_energy"][8], row["far_row_energy"][16]), flush=True)
    (ROOT / "results" / "exp1_spectral_audit.json").write_text(json.dumps(results, indent=1))


if __name__ == "__main__":
    main()
