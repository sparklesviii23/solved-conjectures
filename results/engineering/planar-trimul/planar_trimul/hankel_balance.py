"""Theorem 2: DC-gauge peel + square-root (Hankel cross-Gramian) balanced truncation of Y = A B^T.

DC-gauge peel (exact, two-way ANOVA). For X in R^{N x N} with row means x_r, column means x_c and
grand mean mu,
    X = x_r 1^T + 1 (x_c - mu 1)^T + X_ring = P_X Q_X^T + X_ring,   P_X = [x_r, 1], Q_X = [1, x_c - mu 1],
and X_ring has zero row and column means. Then, exactly,
    A B^T = P_A (Q_A^T Q_B) P_B^T + P_A (B_ring Q_A)^T + (A_ring Q_B) P_B^T + A_ring B_ring^T.
The first three terms are a rank <= 6 factorization L R^T formed in fp32 with O(N^2) work (two
N x N by N x 2 products); only A_ring B_ring^T is compressed or run in fp16.

Square-root balanced truncation of the product. With sketches Y_A = A^T Omega_L = Q_A R_A and
Y_B = B^T Omega_R = Q_B R_B (k-space, N x s), the cross Gramian
    M = Y_A^T Y_B = R_A^T (Q_A^T Q_B) R_B = Omega_L^T (A B^T) Omega_R = U_c Sigma_c V_c^T
ranks k-space directions by what they transmit into A B^T. The biorthogonal projectors
    W_B = Y_B V_r Sigma_r^{-1/2},  W_A = Y_A U_r Sigma_r^{-1/2}   (W_A^T W_B = I_r)
give Y ~= (A W_B)(B W_A)^T = (A B^T Omega_R) M_r^+ (Omega_L^T A B^T): the generalized Nystrom
approximation of the product (rank r, cost O(N^2 s) per power step). It is exact whenever
rank(Omega_L^T A B^T Omega_R) = rank(A B^T) <= r (in particular s = r = N with generic sketches).
Modes of A and B that are orthogonal along k (V_A^T V_B = 0) do not enter M and are discarded,
whereas the self-Gramian basis eig(A^T A + B^T B) ranks them by operand energy.

Square-root balanced truncation is due to Moore (1981) and the square-root form to Laub et al.
(1987) and Tombs-Postlethwaite (1987); the product sketch is the generalized Nystrom method
(Clarkson-Woodruff 2009; Nakatsukasa 2020). The construction here is their application to A B^T.
"""
from __future__ import annotations

import torch

from .v6_blockops import svd_truncate, top_eig


# ----------------------------------------------------------------------------------- DC gauge
def dc_peel(X: torch.Tensor):
    """X [C, N, N] -> (P [C, N, 2], Q [C, N, 2], ring [C, N, N]) with X = P Q^T + ring (exact)."""
    row = X.mean(-1)
    col = X.mean(-2)
    mu = X.mean((-1, -2))
    ring = X - row[..., :, None] - col[..., None, :] + mu[..., None, None]
    one = torch.ones_like(row)
    P = torch.stack([row, one], -1)
    Q = torch.stack([one, col - mu[..., None]], -1)
    return P, Q, ring


def dc_cross_factors(PA, QA, PB, QB, Ar, Br):
    """Rank <= 6 factors (L, R) of the DC terms: P_A Q_A^T B^T + A_ring Q_B P_B^T = L R^T (fp32)."""
    L1 = PA @ (QA.transpose(-1, -2) @ QB)
    L = torch.cat([L1, PA, Ar.to(PA.dtype) @ QB], -1)
    R = torch.cat([PB, Br.to(PA.dtype) @ QA, PB], -1)
    return L, R


# ----------------------------------------------------------------------------------- ring contractions
def contract_dense(A, B, dtype=None):
    if dtype is None:
        return A @ B.transpose(-1, -2)
    return (A.to(dtype) @ B.to(dtype).transpose(-1, -2)).float()


def contract_operand_svd(A, B, r: int):
    """Per-operand best rank-r truncation, then the product."""
    return svd_truncate(A, r) @ svd_truncate(B, r).transpose(-1, -2)


def contract_self_gramian(A, B, r: int):
    """v1-v5 middle-basis rule: V = top-r eigenvectors of A^T A + B^T B, Y = (A V)(B V)^T."""
    G = A.transpose(-1, -2) @ A + B.transpose(-1, -2) @ B
    V = top_eig(G, r)
    return (A @ V) @ (B @ V).transpose(-1, -2)


def contract_optimal(A, B, r: int):
    """Eckart-Young lower bound: best rank-r approximation of the exact product."""
    return svd_truncate(A @ B.transpose(-1, -2), r)


def contract_hankel(A, B, r: int, oversample: int = 8, power: int = 1, seed: int = 0,
                    return_factors: bool = False):
    """Square-root balanced truncation of the product A B^T at rank r (see module docstring)."""
    C, N, _ = A.shape
    s = min(N, r + oversample)
    g = torch.Generator().manual_seed(seed)
    OL = torch.randn(N, s, generator=g).to(A)
    OR = torch.randn(N, s, generator=g).to(A)
    At, Bt = A.transpose(-1, -2), B.transpose(-1, -2)
    YA = At @ OL  # [C, N(k), s]
    YB = Bt @ OR
    work = A.dtype
    qr = lambda X: torch.linalg.qr(X.float())  # noqa: E731  (QR in fp32 when the GEMMs run in fp16)
    for _ in range(power):  # subspace iteration on Y Y^T and Y^T Y, written in k-space
        YA = qr(YA).Q.to(work)
        YB = qr(YB).Q.to(work)
        YA = At @ (A @ (Bt @ (B @ YA)))
        YB = Bt @ (B @ (At @ (A @ YB)))
    QA, RA = qr(YA)
    QB, RB = qr(YB)
    dev = A.device
    RA64, RB64 = RA.cpu().double(), RB.cpu().double()  # s x s algebra in float64 on the host
    K64 = (QA.transpose(-1, -2) @ QB).cpu().double()
    Mx = RA64.transpose(-1, -2) @ K64 @ RB64
    Uc, Sc, Vch = torch.linalg.svd(Mx)
    k = min(r, s)
    keep = Sc[..., :k] > Sc[..., :1] * 1e-12
    inv = torch.where(keep, 1.0 / Sc[..., :k], torch.zeros_like(Sc[..., :k]))
    mid = RB64 @ (Vch[..., :k, :].transpose(-1, -2) * inv[..., None, :]) @ Uc[..., :, :k].transpose(-1, -2) \
        @ RA64.transpose(-1, -2)
    mid = mid.to(device=dev, dtype=work)
    left = A @ QB.to(work)  # A W_B up to the s x s factor
    right = B @ QA.to(work)
    if return_factors:
        return left, mid, right, Sc
    return left @ mid @ right.transpose(-1, -2)


RING = {
    "dense": lambda A, B, r, **kw: contract_dense(A, B),
    "operand_svd": lambda A, B, r, **kw: contract_operand_svd(A, B, r),
    "self_gramian": lambda A, B, r, **kw: contract_self_gramian(A, B, r),
    "hankel": lambda A, B, r, **kw: contract_hankel(A, B, r, **kw),
    "optimal": lambda A, B, r, **kw: contract_optimal(A, B, r),
}


def contract(A, B, r: int, method: str = "hankel", peel: bool = True, **kw):
    """Y = A B^T with optional DC peel; ``method`` compresses (A_ring B_ring^T or A B^T) at rank r."""
    if not peel:
        return RING[method](A, B, r, **kw)
    PA, QA, Ar = dc_peel(A)
    PB, QB, Br = dc_peel(B)
    L, R = dc_cross_factors(PA, QA, PB, QB, Ar, Br)
    return L @ R.transpose(-1, -2) + RING[method](Ar, Br, r, **kw)


# ----------------------------------------------------------------------------------- fp16 chain
def fp16_chain(A0, B0, depth: int = 48, mode: str = "naive", gain: float = 0.1, r: int | None = None,
               device: str = "cpu", ref: list | None = None):
    """48-block chain X_{l+1} = X_l + LN(Y_l), Y_l = A_l B_l^T, A_l = A0 + gain X_l, B_l = B0 + gain X_l^T.

    mode "fp32": every product in fp32 (reference).  "naive": the full product as one fp16 GEMM.
    "peel": DC cross terms in fp32 (rank <= 6), A_ring B_ring^T as one fp16 GEMM.
    "peel_hankel": DC peel, then rank-r balanced truncation of the ring (fp16 GEMMs for the sketches).
    No rescaling of A or B is applied. Returns (finite_all, per-block relative error vs ``ref``, states)."""
    A0, B0 = A0.to(device), B0.to(device)
    X = torch.zeros_like(A0)
    errs, ys, finite = [], [], True
    for l in range(depth):
        A = A0 + gain * X
        B = B0 + gain * X.transpose(-1, -2)
        if mode == "fp32":
            Y = A @ B.transpose(-1, -2)
        elif mode == "naive":
            Y = contract_dense(A, B, torch.float16)
        elif mode in ("peel", "peel_hankel"):
            PA, QA, Ar = dc_peel(A)
            PB, QB, Br = dc_peel(B)
            L, R = dc_cross_factors(PA, QA, PB, QB, Ar, Br)
            if mode == "peel":
                ring = contract_dense(Ar, Br, torch.float16)
            else:
                ring = contract_hankel(Ar.half(), Br.half(), r, power=0).float()
            Y = L @ R.transpose(-1, -2) + ring
        else:
            raise ValueError(mode)
        finite = finite and bool(torch.isfinite(Y).all())
        mu = Y.mean((-1, -2), keepdim=True)
        sd = Y.std(dim=(-1, -2), keepdim=True)
        Yn = (Y - mu) / sd
        X = X + Yn
        ys.append(Yn.cpu())
        if ref is not None:
            errs.append(float((Yn.cpu() - ref[l]).norm() / ref[l].norm()))
    return finite and bool(torch.isfinite(X).all()), errs, ys


__all__ = ["dc_peel", "dc_cross_factors", "contract_dense", "contract_operand_svd", "contract_self_gramian",
           "contract_optimal", "contract_hankel", "contract", "fp16_chain", "RING"]
