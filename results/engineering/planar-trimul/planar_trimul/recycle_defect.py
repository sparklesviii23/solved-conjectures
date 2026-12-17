"""Theorem 5: recycle-derivative defect correction and sigma-delta basis feedback.

Recycle derivative. For block l at recycle tau with operands A^tau, B^tau and stored anchors
(A^{tau-1}, B^{tau-1}, Y^{tau-1}), the bilinear identity

    A^tau (B^tau)^T = A^{tau-1} (B^{tau-1})^T + dA (B^{tau-1})^T + A^tau dB^T,   dA = A^tau - A^{tau-1},

holds exactly for any anchors. Only the two differential products are compressed (rank r, H^2):
    Y^tau = Y^{tau-1} + H2_r(dA, B^{tau-1}) + H2_r(A^tau, dB).
The injected error per recycle scales with ||dA||, ||dB|| (which shrink when the recycle iteration
converges) instead of with ||A||, ||B||. The anchor error (H^2 anchor at tau = 1, or bf16 storage of
anchors) is not removed by later recycles: it is a floor. With r = b and fp32 anchors the scheme is
exact.

Sigma-delta feedback. After block l the far residual R = X_far - P_U X_far P_V of each operand is
sketched (R Omega, Omega^T R; s columns) and its block Grams are added to the basis selection of
block l + 1 (transposed, since consecutive blocks alternate outgoing / incoming). This feeds the
directions that block l failed to capture into the next block's bases.

Channel grouping G: G groups of C / G channels share bases (G = C is per-channel).
"""
from __future__ import annotations

from dataclasses import dataclass, field

import torch

from .stress_bench import P5, recycle_input, run_stack
from .v6_blockops import _group_sum, as_far, h2_emulate, project_far


# ----------------------------------------------------------------------------------- recycle runner
@dataclass
class RecycleRunner:
    p5: P5
    method: str = "dense"  # "dense" | "h2" | "derivative" | "sigma_delta"
    r: int = 12
    G: int | None = None
    anchor: str = "dense"  # derivative only: tau = 1 contraction "dense" or "h2"
    anchor_dtype: torch.dtype = torch.float32
    store: dict = field(default_factory=dict)
    tau: int = 0
    diag: list | None = None  # derivative: per (tau, l) relative errors of the compressed terms
    sd: object = None

    def _h2(self, A, B):
        base = self.p5.base
        return h2_emulate(A, B, base.far, base.b, self.r, self.G)

    def contract(self, l: int, A: torch.Tensor, B: torch.Tensor) -> torch.Tensor:
        if self.method == "dense":
            return A @ B.transpose(-1, -2)
        if self.method == "h2":
            return self._h2(A, B)
        if self.method == "sigma_delta":
            return self.sd(l, A, B)
        if self.method != "derivative":
            raise ValueError(self.method)
        if self.tau == 1 or l not in self.store:
            Y = A @ B.transpose(-1, -2) if self.anchor == "dense" else self._h2(A, B)
        else:
            Ap, Bp, Yp = (t.float() for t in self.store[l])
            dA, dB = A - Ap, B - Bp
            t1, t2 = self._h2(dA, Bp), self._h2(A, dB)
            Y = Yp + t1 + t2
            if self.diag is not None:
                e1, e2 = dA @ Bp.transpose(-1, -2), A @ dB.transpose(-1, -2)
                self.diag.append(dict(tau=self.tau, l=l, rel_dA=float(dA.norm() / A.norm()),
                                      eps_diff=float(((t1 - e1).norm() ** 2 + (t2 - e2).norm() ** 2).sqrt()
                                                     / (e1.norm() ** 2 + e2.norm() ** 2).sqrt()),
                                      eps_full=float((self._h2(A, B) - A @ B.transpose(-1, -2)).norm()
                                                     / (A @ B.transpose(-1, -2)).norm())))
        dt = self.anchor_dtype
        self.store[l] = (A.to(dt), B.to(dt), Y.to(dt))
        return Y

    def anchor_bytes(self) -> int:
        return sum(t.numel() * t.element_size() for v in self.store.values() for t in v)

    def run(self) -> list:
        """Returns the recycle states Z^(1..n)."""
        base = self.p5.base
        z_prev, out = None, []
        for tau in range(1, self.p5.n_recycle + 1):
            self.tau = tau
            if self.method == "sigma_delta":
                self.sd = SigmaDeltaPlan(base.far, base.b, self.r, self.G)
            zin = recycle_input(base.z0, z_prev, self.p5.gamma, base.mask)
            z = run_stack(zin, base.weights, self.contract, base.mask)
            out.append(z)
            z_prev = z
        return out


# ----------------------------------------------------------------------------------- sigma-delta
@dataclass
class SigmaDeltaPlan:
    """contract(l, A, B) with grouped H^2 bases and residual-sketch feedback into block l + 1."""
    far: torch.Tensor
    b: int
    r: int
    G: int | None = None
    s: int = 8
    weight: float = 1.0
    feedback: bool = True
    seed: int = 0
    split: int | None = None  # optional Theorem 3 wormholes (combined runs)
    budget: int = 0
    _extra: tuple | None = None

    def __post_init__(self):
        self.far = as_far(self.far)

    def _sketch_grams(self, R: torch.Tensor, G: int):
        C, n, _ = R.shape
        M = n // self.b
        g = torch.Generator().manual_seed(self.seed)
        Om = torch.randn(n, self.s, generator=g).to(R) / self.s ** 0.5
        RO = (R @ Om).reshape(C, M, self.b, self.s)  # row clusters
        OR = (Om.T @ R).reshape(C, self.s, M, self.b)  # column clusters
        rowG = _group_sum(torch.einsum("cuis,cujs->cuij", RO, RO), G)
        colG = _group_sum(torch.einsum("csui,csuj->cuij", OR, OR), G)
        return rowG, colG

    def __call__(self, l: int, A: torch.Tensor, B: torch.Tensor) -> torch.Tensor:
        C = A.shape[0]
        G = self.G or C
        row_extra = col_extra = None
        if self.feedback and self._extra is not None:
            (rA, rB, cV) = self._extra
            row_extra, col_extra = (self.weight * rA, self.weight * rB), self.weight * cV
        Y, aux = h2_emulate(A, B, self.far, self.b, self.r, G, row_extra, col_extra, return_aux=True)
        if self.split is not None and l == self.split and self.budget > 0 and aux is not None:
            from .v6_blockops import far_residual_energy
            from .wormhole_h2 import select_wormholes
            M = A.shape[-1] // self.b
            self.far, _ = select_wormholes(far_residual_energy(aux["Afar"], aux["Bfar"], aux["bases"], M, self.b),
                                           self.far, self.budget)
            Y, aux = h2_emulate(A, B, self.far, self.b, self.r, G, row_extra, col_extra, return_aux=True)
        if self.feedback and aux is not None:
            M = A.shape[-1] // self.b
            bs = aux["bases"]
            RA = aux["Afar"] - project_far(aux["Afar"], bs.UA, bs.V, M, self.b)
            RB = aux["Bfar"] - project_far(aux["Bfar"], bs.UB, bs.V, M, self.b)
            # next block has the opposite orientation: its operands are (approximately) the transposes
            RA, RB = RA.transpose(-1, -2), RB.transpose(-1, -2)
            rA, cA = self._sketch_grams(RA, G)
            rB, cB = self._sketch_grams(RB, G)
            self._extra = (rA, rB, cA + cB)
        return Y


__all__ = ["RecycleRunner", "SigmaDeltaPlan"]
