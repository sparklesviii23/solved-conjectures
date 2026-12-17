"""Stage 6: differentiable triangle multiplicative update with a selectable contraction.

``TriangleMultiplication(c_z, c_h, direction, contraction)`` follows the gated update

    z_n = LN(z);  a = sigmoid(W_ag z_n) * (W_ap z_n);  b = sigmoid(W_bg z_n) * (W_bp z_n)
    y   = contraction(a, b)            # outgoing: A B^T, incoming: A^T B, per channel
    dz  = sigmoid(W_g z_n) * W_z LN(y)

``contraction`` is "dense", "h2" (flat block low rank) or "htree" (hierarchical, A_H B^T).
Inputs are in leaf order already (the stack permutes once and unpermutes once), with
padding slots masked out of a and b.
"""
from __future__ import annotations

import torch
from torch import nn

from .admissibility import BlockPlan, TreePartition
from .h2_trimul import H2Config, H2Operator, dense_trimul
from .htree_trimul import htree_trimul_permuted
from .planar_layout import Layout


class TriangleMultiplication(nn.Module):
    def __init__(self, c_z: int = 128, c_h: int = 128, direction: str = "outgoing"):
        super().__init__()
        assert direction in ("outgoing", "incoming")
        self.direction = direction
        self.c_h = c_h
        self.ln_in = nn.LayerNorm(c_z)
        self.ln_out = nn.LayerNorm(c_h)
        self.a_p = nn.Linear(c_z, c_h, bias=False)
        self.a_g = nn.Linear(c_z, c_h, bias=False)
        self.b_p = nn.Linear(c_z, c_h, bias=False)
        self.b_g = nn.Linear(c_z, c_h, bias=False)
        self.g = nn.Linear(c_z, c_z, bias=False)
        self.z = nn.Linear(c_h, c_z, bias=False)
        self.contraction = "dense"
        self.op: H2Operator | None = None
        self.part: TreePartition | None = None
        self.rank = 16

    def configure(self, contraction: str, plan: BlockPlan | None = None, cfg: H2Config | None = None,
                  part: TreePartition | None = None, device=None, dtype=torch.float32):
        self.contraction = contraction
        if contraction == "h2":
            self.op = H2Operator(plan, cfg or H2Config(), device, dtype)
            self.rank = self.op.r
        elif contraction == "htree":
            self.part = part
            self.rank = (cfg or H2Config()).rank
        return self

    def contract(self, a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
        """a, b: [C_h, N_pad, N_pad] -> y: [C_h, N_pad, N_pad]."""
        if self.contraction == "dense":
            return dense_trimul(a, b, self.direction)
        if self.direction == "incoming":
            a, b = a.transpose(-1, -2), b.transpose(-1, -2)
        if self.contraction == "h2":
            return self.op(a.contiguous(), b.contiguous())
        if self.contraction == "htree":
            return htree_trimul_permuted(a.contiguous(), b.contiguous(), self.part, self.rank)
        raise ValueError(self.contraction)

    def forward(self, z: torch.Tensor, mask: torch.Tensor | None = None) -> torch.Tensor:
        """z: [N, N, C_z]; mask: [N, N] (0 on padding). Returns the update dz (no residual)."""
        zn = self.ln_in(z)
        a = torch.sigmoid(self.a_g(zn)) * self.a_p(zn)
        b = torch.sigmoid(self.b_g(zn)) * self.b_p(zn)
        if mask is not None:
            a = a * mask[..., None]
            b = b * mask[..., None]
        y = self.contract(a.permute(2, 0, 1).contiguous(), b.permute(2, 0, 1).contiguous())
        y = y.permute(1, 2, 0)
        return torch.sigmoid(self.g(zn)) * self.z(self.ln_out(y))


class TriangleStack(nn.Module):
    """Alternating outgoing / incoming updates with residual connections: z <- z + dz_l."""

    def __init__(self, depth: int = 48, c_z: int = 128, c_h: int = 128, seed: int = 0):
        super().__init__()
        g = torch.Generator().manual_seed(seed)
        self.blocks = nn.ModuleList(
            TriangleMultiplication(c_z, c_h, "outgoing" if i % 2 == 0 else "incoming") for i in range(depth))
        with torch.no_grad():
            for p in self.parameters():
                if p.dim() == 2:
                    p.copy_(torch.randn(p.shape, generator=g) / p.shape[1] ** 0.5)

    def forward(self, z: torch.Tensor, mask: torch.Tensor | None = None, collect: bool = False):
        states = []
        for blk in self.blocks:
            z = z + blk(z, mask)
            if collect:
                states.append(z)
        return (z, states) if collect else z

    @staticmethod
    def to_leaf_order(z: torch.Tensor, layout: Layout):
        """[N, N, C] -> ([N_pad, N_pad, C], mask[N_pad, N_pad]) in leaf order: one permutation."""
        zp = layout.permute(z.permute(2, 0, 1)).permute(1, 2, 0)
        real = torch.as_tensor(layout.perm < layout.n, device=z.device, dtype=z.dtype)
        return zp, real[:, None] * real[None, :]

    @staticmethod
    def from_leaf_order(zp: torch.Tensor, layout: Layout) -> torch.Tensor:
        return layout.unpermute(zp.permute(2, 0, 1)).permute(1, 2, 0)
