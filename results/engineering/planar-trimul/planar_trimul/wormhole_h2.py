"""Theorem 3: depth-evolving near field ("topological wormholes") for deep H^2 stacks.

A static plan fixes the far set F_0 from the graph geometry at block 0. If late blocks develop
high-rank content in some far blocks (couplings the planar geometry does not predict), the rank-r
far approximation of those blocks fails for every later block. The evolving plan
    F_l = F_0                      for l < L_split,
    F_l = F_0 minus W              for l >= L_split,
promotes a bounded set W of far pairs (budget alpha * M unordered pairs) to the exact near field.
W is chosen at block L_split by the exact far residual energy of the H^2 bases of that block,

    e_uv = sum_{c, X in {A, B}} ||X_c[u,v]||_F^2 - ||U_X[u]^T X_c[u,v] V[v]||_F^2,

(one O(N^2) block-norm pass plus O(F r^2) core norms; bases are those already built for the block).

Statement (exact): for any wormhole set W, the evolving-plan stack equals the dense stack when r = b,
and for every block l >= L_split the far approximation error is bounded by the residual energy of
F_0 minus W, which is <= that of F_0. The empirical question is how much of the late-block error the
budget removes on P3 (and how little on the white-noise falsifier); see RESULTS_V6.md.
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field

import numpy as np
import torch

from .v6_blockops import as_far, far_residual_energy, h2_emulate


def select_wormholes(score: torch.Tensor, far: torch.Tensor, budget: int) -> tuple[torch.Tensor, np.ndarray]:
    """Top-``budget`` unordered far pairs by score[u,v] + score[v,u]; returns (new far mask, pairs)."""
    s = (score + score.T).cpu().numpy()
    f = far.cpu().numpy()
    iu = np.argwhere(np.triu(f, 1))
    if len(iu) == 0 or budget <= 0:
        return far.clone(), np.zeros((0, 2), np.int64)
    vals = s[iu[:, 0], iu[:, 1]]
    top = iu[np.argsort(-vals, kind="stable")[:budget]]
    new = f.copy()
    new[top[:, 0], top[:, 1]] = False
    new[top[:, 1], top[:, 0]] = False
    return torch.from_numpy(new), top


def plan_update_seconds(far: np.ndarray, b: int, repeat: int = 5) -> dict:
    """Wall time of rebuilding the v1 BlockPlan and the v5 GPU index tables for a new far mask."""
    from .admissibility import BlockPlan
    from .v5_csr import CSRTables
    t_csr, t_plan = [], []
    for _ in range(repeat):
        t0 = time.perf_counter()
        CSRTables(far)
        t1 = time.perf_counter()
        BlockPlan.from_far(far, b)
        t2 = time.perf_counter()
        t_csr.append(t1 - t0)
        t_plan.append(t2 - t1)
    return dict(csr_ms=1e3 * float(np.median(t_csr)), blockplan_ms=1e3 * float(np.median(t_plan)))


@dataclass
class EvolvingPlan:
    """contract(l, A, B) for ``run_stack``: per-block rank schedule, optional wormholes at ``split``."""
    far0: torch.Tensor
    b: int
    rank_of: object  # callable l -> r
    G: int | None = None
    split: int | None = None
    budget: int = 0
    far: torch.Tensor | None = None
    log: dict = field(default_factory=dict)

    def __post_init__(self):
        self.far0 = as_far(self.far0)
        self.far = self.far0.clone()

    def __call__(self, l: int, A: torch.Tensor, B: torch.Tensor) -> torch.Tensor:
        r = self.rank_of(l)
        if self.split is not None and l == self.split and self.budget > 0:
            Y, aux = h2_emulate(A, B, self.far, self.b, r, self.G, return_aux=True)
            if aux is None:
                return Y
            M = A.shape[-1] // self.b
            t0 = time.perf_counter()
            score = far_residual_energy(aux["Afar"], aux["Bfar"], aux["bases"], M, self.b)
            t1 = time.perf_counter()
            self.far, pairs = select_wormholes(score, self.far, self.budget)
            t2 = time.perf_counter()
            self.log.update(score_ms=1e3 * (t1 - t0), select_ms=1e3 * (t2 - t1), pairs=pairs,
                            far_before=int(self.far0.sum()), far_after=int(self.far.sum()), score=score)
            return h2_emulate(A, B, self.far, self.b, r, self.G)
        return h2_emulate(A, B, self.far, self.b, r, self.G)


def constant(r: int):
    return lambda l: r


def reverse_adaptive(r_early: int, r_late: int, switch: int = 24):
    return lambda l: r_early if l < switch else r_late


def dense_first(r: int, n_exact: int, b: int):
    return lambda l: b if l < n_exact else r


__all__ = ["select_wormholes", "plan_update_seconds", "EvolvingPlan", "constant", "reverse_adaptive",
           "dense_first"]
