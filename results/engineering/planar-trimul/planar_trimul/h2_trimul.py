"""Stage 4A: flat H^2 uniform block-low-rank triangle multiplicative contraction.

Notation (outgoing convention, one channel c): Y = A B^T with A, B in R^{N_pad x N_pad},
blocked into M x M tiles of size b. F is the symmetric far-field block mask of a
``BlockPlan``; N(u) is the near list of cluster u (complement of F, contains u).

    A = A_near + A_far,   A_far[u, k] ~= U_A[u] S_A[u, k] V[k]^T      (k in F(u))
    B = B_near + B_far,   B_far[v, k] ~= U_B[v] S_B[v, k] V[k]^T      (k in F(v))

    A B^T = A_near B_near^T + A_near B_far^T + A_far B_near^T + A_far B_far^T

Term 1 is an exact block-sparse product over k-centred near pairs, terms 2 and 3 use
the shared middle basis V[k], term 4 is the r x r core product. With r = b every basis
is a full orthogonal matrix and the result equals the dense product up to round-off.

All hot-path operations are batched tensor operations (einsum, gather, index_add);
no Python loop runs over the block indices u, v or k.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import torch

from .admissibility import BlockPlan
from .fast_jl import Sketch


def dense_trimul(A: torch.Tensor, B: torch.Tensor, direction: str = "outgoing") -> torch.Tensor:
    """Exact reference: outgoing Y = A B^T, incoming Y = A^T B (per channel, batch dims first)."""
    if direction == "outgoing":
        return A @ B.transpose(-1, -2)
    if direction == "incoming":
        return A.transpose(-1, -2) @ B
    raise ValueError(direction)


@dataclass
class H2Config:
    rank: int = 16
    oversample: int = 4
    basis: str = "svd"  # "svd" (randomized SVD truncation) or "qr" (first r sketch directions)
    sketch: str = "gaussian"  # "gaussian" | "rademacher" | "srht"
    power_iters: int = 0
    detach_basis: bool = False
    seed: int = 0


class H2Operator:
    """Caches the sketch operators for one (plan, config, device, dtype)."""

    def __init__(self, plan: BlockPlan, cfg: H2Config, device, dtype=torch.float32):
        self.plan = plan.to(device, dtype)
        self.cfg = cfg
        m, b = plan.m, plan.b
        self.r = min(cfg.rank, b)
        self.s = min(self.r + cfg.oversample, b)
        sk = cfg.sketch if (cfg.sketch != "srht" or self.s <= b) else "gaussian"
        self.sk_rowA = Sketch(sk, m, b, self.s, cfg.seed + 1, device, dtype)
        self.sk_rowB = Sketch(sk, m, b, self.s, cfg.seed + 2, device, dtype)
        self.sk_colA = Sketch(sk, m, b, self.s, cfg.seed + 3, device, dtype)
        self.sk_colB = Sketch(sk, m, b, self.s, cfg.seed + 4, device, dtype)
        g = torch.Generator().manual_seed(cfg.seed + 5)
        self.fallback = torch.randn(m, b, self.s, generator=g, dtype=torch.float64).to(device=device, dtype=dtype)
        self.has_far = self.plan.far.any(1)
        self.farf = self.plan.far.to(dtype)
        self.mem_budget = 512 * 2 ** 20

    # ------------------------------------------------------------------ bases
    def _finish_basis(self, Y: torch.Tensor, rows, cols=None) -> torch.Tensor:
        """Y: [C, M, b, s] sketch; rows: tuple of [C, M, b, Ncols] block rows the basis must capture."""
        Y = torch.where(self.has_far[None, :, None, None], Y, self.fallback[None])
        Q = torch.linalg.qr(Y).Q
        if self.cfg.basis == "qr" or self.r == Q.shape[-1]:
            U = Q[..., : self.r]
        elif self.cfg.basis == "svd":
            with torch.no_grad():
                G = 0
                if rows is not None:
                    Qt = Q.detach().transpose(-1, -2)
                    for part in rows:
                        proj = Qt @ part.detach()  # [C, M, s, Ncols]
                        G = G + proj @ proj.transpose(-1, -2)
                else:  # column blocks: proj_k^T = X[:, k] Q_k
                    for X5 in cols:
                        Cc, M, b, _, _ = X5.shape
                        T = torch.einsum("cnkj,ckjs->cnks", X5.detach().reshape(Cc, M * b, M, b), Q.detach())
                        G = G + torch.einsum("cnks,cnkt->ckst", T, T)
                _, E = torch.linalg.eigh(G.cpu().double())
                E = E.to(device=G.device, dtype=G.dtype)
                E = E.flip(-1)[..., : self.r]
            U = Q @ E
        else:
            raise ValueError(self.cfg.basis)
        return U.detach() if self.cfg.detach_basis else U

    def _power(self, X: torch.Tensor, Y: torch.Tensor) -> torch.Tensor:
        for _ in range(self.cfg.power_iters):
            Y = X @ (X.transpose(-1, -2) @ Y)
        return Y

    def row_basis(self, Xfar: torch.Tensor, sk: Sketch) -> torch.Tensor:
        C, M, b, _, _ = Xfar.shape
        Xr = Xfar.reshape(C, M * b, M * b)
        Y = self._power(Xr, sk.right(Xr)).view(C, M, b, self.s)
        return self._finish_basis(Y, (Xr.view(C, M, b, M * b),))

    def col_basis(self, Afar: torch.Tensor, Bfar: torch.Tensor) -> torch.Tensor:
        """Shared middle basis V[k] for the column blocks k of [A_far; B_far] (no N x N transposes)."""
        C, M, b, _, _ = Afar.shape
        n = M * b
        Ar, Br = Afar.reshape(C, n, n), Bfar.reshape(C, n, n)
        Z = self.sk_colA.left(Ar) + self.sk_colB.left(Br)  # [C, s, N] = Omega^T X
        for _ in range(self.cfg.power_iters):
            Z = (Z @ Ar.transpose(-1, -2)) @ Ar + (Z @ Br.transpose(-1, -2)) @ Br
        Y = Z.view(C, self.s, M, b).permute(0, 2, 3, 1)  # [C, M, b, s]
        return self._finish_basis(Y, None, cols=(Afar, Bfar))

    # ------------------------------------------------------------------ terms
    @staticmethod
    def cores(U: torch.Tensor, Xfar: torch.Tensor, V: torch.Tensor) -> torch.Tensor:
        """S[c, u, k] = U[u]^T Xfar[u, k] V[k]  -> [C, M, M, r, r]."""
        T = torch.einsum("cuir,cuikj->curkj", U, Xfar)
        return torch.einsum("curkj,ckjt->cukrt", T, V)

    def _chunk(self, C: int, per_item: int) -> int:
        """Items per chunk so one intermediate stays under ``mem_budget`` bytes."""
        return max(1, int(self.mem_budget // max(1, C * per_item * 4)))

    def near_near(self, Ab: torch.Tensor, Bb: torch.Tensor, out: torch.Tensor | None = None) -> torch.Tensor:
        """Term 1: Y[u, v] = sum_{k in N(u) & N(v)} A[u, k] B[v, k]^T, one GEMM of depth |N(u) & N(v)| b per pair.

        With ``out`` ([C, N, N], no autograd) the tiles are added in place."""
        C, M, b, _, _ = Ab.shape
        Ablk = Ab.permute(0, 1, 3, 2, 4)
        Bblk = Bb.permute(0, 1, 3, 2, 4)
        inplace = out is not None
        acc = out.view(C, M, b, M, b).permute(0, 1, 3, 2, 4) if inplace else Ab.new_zeros(C, M * M, b, b)
        for keys, K, mask in self.plan.pair_buckets:  # O(log M) degree buckets
            D = K.shape[1]
            step = self._chunk(C, 2 * D * b * b)
            for i in range(0, keys.shape[0], step):  # memory tiling only
                u, v = keys[i:i + step, 0], keys[i:i + step, 1]
                Kc, mc = K[i:i + step], mask[i:i + step]
                n = u.shape[0]
                Ag = Ablk[:, u[:, None], Kc]
                Ag = Ag.mul_(mc[None, :, :, None, None]) if inplace else Ag * mc[None, :, :, None, None]
                Ag = Ag.permute(0, 1, 3, 2, 4).reshape(C, n, b, D * b)
                Bg = Bblk[:, v[:, None], Kc].permute(0, 1, 3, 2, 4).reshape(C, n, b, D * b)
                tiles = Ag @ Bg.transpose(-1, -2)
                if inplace:
                    acc[:, u, v] += tiles
                else:
                    acc[:, u * M + v] = tiles
        if inplace:
            return out
        return acc.view(C, M, M, b, b).permute(0, 1, 3, 2, 4).reshape(C, M * b, M * b)

    def near_far(self, Ab: torch.Tensor, V: torch.Tensor, S_other: torch.Tensor, U_other: torch.Tensor,
                 out: torch.Tensor | None = None) -> torch.Tensor:
        """Term 2: Y[u, :] = [A[u, k] V[k]]_{k in N(u)} @ [W[k, :]]_{k in N(u)},  W[k, v] = S_B[v, k]^T U_B[v]^T."""
        C, M, b, _, _ = Ab.shape
        n = M * b
        r = self.r
        Ablk = Ab.permute(0, 1, 3, 2, 4)
        W = torch.einsum("cvkqt,cvjq->cktvj", S_other, U_other).reshape(C, M, r, n)  # [C, M(k), r, N]
        inplace = out is not None
        out = out.view(C, M, b, n) if inplace else Ab.new_zeros(C, M, b, n)
        for keys, K, mask in self.plan.row_buckets:
            D = K.shape[1]
            step = self._chunk(C, D * (b * b + r * n))
            for i in range(0, keys.shape[0], step):  # memory tiling only
                u = keys[i:i + step, 0]
                Kc, mc = K[i:i + step], mask[i:i + step]
                m = u.shape[0]
                P = (Ablk[:, u[:, None], Kc] * mc[None, :, :, None, None]) @ V[:, Kc]  # [C, m, D, b, r]
                P = P.permute(0, 1, 3, 2, 4).reshape(C, m, b, D * r)
                if inplace:
                    out[:, u] += P @ W[:, Kc].reshape(C, m, D * r, n)
                else:
                    out[:, u] = P @ W[:, Kc].reshape(C, m, D * r, n)
        return out.reshape(C, n, n)

    def far_near(self, Bb: torch.Tensor, V: torch.Tensor, S_A: torch.Tensor, U_A: torch.Tensor,
                 out: torch.Tensor | None = None) -> torch.Tensor:
        """Term 3 = A_far B_near^T, written column block by column block:
        Y[:, v] = [Wa[k]]_{k in N(v)} @ [B[v, k] V[k]]^T,  Wa[k][(u, i), t] = (U_A[u] S_A[u, k])[i, t]."""
        C, M, b, _, _ = Bb.shape
        n = M * b
        r = self.r
        Bblk = Bb.permute(0, 1, 3, 2, 4)
        Wa = torch.einsum("cuir,cukrt->ckuit", U_A, S_A).reshape(C, M, n, r)  # [C, M(k), N, r]
        inplace = out is not None
        out = out.view(C, n, M, b) if inplace else Bb.new_zeros(C, n, M, b)
        for keys, K, mask in self.plan.row_buckets:
            D = K.shape[1]
            step = self._chunk(C, D * (b * b + r * n) + n * b)
            for i in range(0, keys.shape[0], step):  # memory tiling only
                v = keys[i:i + step, 0]
                Kc, mc = K[i:i + step], mask[i:i + step]
                m = v.shape[0]
                P = (Bblk[:, v[:, None], Kc] * mc[None, :, :, None, None]) @ V[:, Kc]  # [C, m, D, b, r]
                P = P.permute(0, 1, 3, 2, 4).reshape(C, m, b, D * r)
                Wg = Wa[:, Kc].permute(0, 1, 3, 2, 4).reshape(C, m, n, D * r)
                if inplace:
                    out[:, :, v] += (Wg @ P.transpose(-1, -2)).permute(0, 2, 1, 3)
                else:
                    out[:, :, v] = (Wg @ P.transpose(-1, -2)).permute(0, 2, 1, 3)
        return out.reshape(C, n, n)

    def far_far(self, UA, SA, SB, UB) -> torch.Tensor:
        C, M, _, r, _ = SA.shape
        b = UA.shape[2]
        SA2 = SA.permute(0, 1, 3, 2, 4).reshape(C, M * r, M * r)
        SB2 = SB.permute(0, 1, 3, 2, 4).reshape(C, M * r, M * r)
        core = (SA2 @ SB2.transpose(-1, -2)).view(C, M, r, M, r)
        X1 = torch.einsum("cuir,curvq->cuivq", UA, core)
        return torch.einsum("cuivq,cvjq->cuivj", X1, UB).reshape(C, M * b, M * b)

    # ------------------------------------------------------------------ main
    def __call__(self, A: torch.Tensor, B: torch.Tensor, return_terms: bool = False):
        """A, B: [C, N_pad, N_pad] already permuted and padded; outgoing convention."""
        C, n, _ = A.shape
        M, b = self.plan.m, self.plan.b
        assert n == M * b
        Ab, Bb = A.view(C, M, b, M, b), B.view(C, M, b, M, b)
        if not bool(self.has_far.any()):
            Y1 = self.near_near(Ab, Bb)
            return (Y1, {"near_near": Y1}) if return_terms else Y1
        Fm = self.farf[None, :, None, :, None]
        Afar, Bfar = Ab * Fm, Bb * Fm
        UA = self.row_basis(Afar, self.sk_rowA)
        UB = self.row_basis(Bfar, self.sk_rowB)
        V = self.col_basis(Afar, Bfar)
        SA = self.cores(UA, Afar, V)
        SB = self.cores(UB, Bfar, V)
        if return_terms or torch.is_grad_enabled():
            Y2 = self.near_far(Ab, V, SB, UB)
            Y3 = self.far_near(Bb, V, SA, UA)
            Y4 = self.far_far(UA, SA, SB, UB)
            Y1 = self.near_near(Ab, Bb)
            Y = Y1 + Y2 + Y3 + Y4
        else:
            Y = self.far_far(UA, SA, SB, UB)
            self.near_far(Ab, V, SB, UB, out=Y)
            self.far_near(Bb, V, SA, UA, out=Y)
            self.near_near(Ab, Bb, out=Y)
        if return_terms:
            return Y, {"near_near": Y1, "near_far": Y2, "far_near": Y3, "far_far": Y4}
        return Y


def h2_trimul(A: torch.Tensor, B: torch.Tensor, layout, plan: BlockPlan, cfg: H2Config | None = None,
              direction: str = "outgoing", channel_chunk: int | None = None, op: H2Operator | None = None) -> torch.Tensor:
    """Full pipeline on [C, N, N] tensors in original vertex order.

    Permute once, contract in leaf order, unpermute once. ``incoming`` uses A^T B = (A^T)(B^T)^T.
    """
    cfg = cfg or H2Config()
    if direction == "incoming":
        A, B = A.transpose(-1, -2), B.transpose(-1, -2)
    elif direction != "outgoing":
        raise ValueError(direction)
    op = op or H2Operator(plan, cfg, A.device, A.dtype)
    Ap, Bp = layout.permute(A), layout.permute(B)
    C = A.shape[0]
    cc = channel_chunk or C
    outs = [op(Ap[i:i + cc], Bp[i:i + cc]) for i in range(0, C, cc)]
    return layout.unpermute(torch.cat(outs, 0))


def flop_model(n_pad: int, b: int, r: int, s: int, far_fraction: float, near_degree: int, C: int = 1) -> dict:
    """Leading-order multiply-add counts (x2 for FLOPs) of each stage, per the derivation in RESULTS.md."""
    M = n_pad // b
    d = near_degree
    dense = 2 * n_pad ** 3
    sketch = 2 * 2 * n_pad * n_pad * s * 2 + 2 * n_pad * n_pad * s * 2  # row sketches A,B + column sketches
    cores = 2 * 2 * (n_pad * n_pad * r + M * M * b * r * r)
    t1 = 2 * M * d * d * b ** 3
    t23 = 2 * 2 * (M * d * b * b * r + M * d * b * r * n_pad + M * M * r * r * b)
    t4 = 2 * (M * r) ** 3 + 2 * 2 * n_pad * n_pad * r
    out = dict(dense=dense, sketch=sketch, cores=cores, near_near=t1, cross=t23, far_far=t4)
    out["h2_total"] = sketch + cores + t1 + t23 + t4
    return {k: v * C for k, v in out.items()}


def rel_fro(Y: torch.Tensor, Yref: torch.Tensor) -> float:
    return float(torch.linalg.vector_norm((Y - Yref).double()) / torch.linalg.vector_norm(Yref.double()))


def rel_spec(Y: torch.Tensor, Yref: torch.Tensor) -> float:
    """Max over channels of ||Y_c - Yref_c||_2 / ||Yref_c||_2."""
    D = (Y - Yref).double()
    num = torch.linalg.matrix_norm(D, ord=2)
    den = torch.linalg.matrix_norm(Yref.double(), ord=2)
    return float((num / den).max())


__all__ = ["dense_trimul", "H2Config", "H2Operator", "h2_trimul", "flop_model", "rel_fro", "rel_spec", "math"]
