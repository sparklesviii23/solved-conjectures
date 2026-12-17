"""v6 shared block operations: flat H^2 projection of the far field with exact, grouped bases.

For operands A, B in R^{C x N x N} (leaf order, M x M tiles of size b) and a symmetric far mask F,
the v1-v5 flat H^2 contraction evaluates

    Y = (A_near + P_UA A_far P_V) (B_near + P_UB B_far P_V)^T,

where P_UA = blockdiag_u(U_A[u] U_A[u]^T) (row bases per cluster), P_V = blockdiag_k(V[k] V[k]^T)
(shared middle basis per cluster) and A_near = A * (1 - F). ``H2Operator`` builds the bases from
randomized sketches; this module builds them from the exact block Gram matrices (the optimal bases
for each block row / column), so a comparison against it is a comparison against the best basis
choice of the v5 approximation family. The product is formed densely (O(C N^3)): this module is an
accuracy instrument for N <= 2048, not a fast path.

Channel grouping: G groups of C / G channels share one basis per cluster (G = C: per-channel bases,
G = 1: one basis for all channels). ``row_extra`` / ``col_extra`` add [G, M, b, b] Gram terms to the
basis selection (used by the sigma-delta feedback of Theorem 5).
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import torch


def as_far(far, device=None) -> torch.Tensor:
    f = torch.as_tensor(np.asarray(far) if not torch.is_tensor(far) else far).bool()
    return f.to(device) if device is not None else f


def full_mask(far: torch.Tensor, b: int, dtype=torch.float32) -> torch.Tensor:
    """M x M block mask -> N x N entry mask (Kronecker product with a b x b block of ones)."""
    return far.to(dtype).repeat_interleave(b, 0).repeat_interleave(b, 1)


def top_eig(G: torch.Tensor, r: int) -> torch.Tensor:
    """Top-r eigenvectors of symmetric PSD [..., b, b] (float64 eigh, returned in G's dtype)."""
    _, E = torch.linalg.eigh(G.double())
    return E.flip(-1)[..., :r].to(G.dtype).contiguous()


def _group_sum(X: torch.Tensor, G: int) -> torch.Tensor:
    C = X.shape[0]
    assert C % G == 0, (C, G)
    return X.reshape(G, C // G, *X.shape[1:]).sum(1)


def _expand(Q: torch.Tensor, C: int) -> torch.Tensor:
    G = Q.shape[0]
    return Q.repeat_interleave(C // G, 0)


def row_gram(Xfar: torch.Tensor, M: int, b: int) -> torch.Tensor:
    C, n, _ = Xfar.shape
    Xr = Xfar.reshape(C, M, b, n)
    return torch.einsum("cuin,cujn->cuij", Xr, Xr)


def col_gram(Xfar: torch.Tensor, M: int, b: int) -> torch.Tensor:
    C, n, _ = Xfar.shape
    Xc = Xfar.reshape(C, n, M, b)
    return torch.einsum("cnki,cnkj->ckij", Xc, Xc)


@dataclass
class H2Bases:
    UA: torch.Tensor  # [C, M, b, r]
    UB: torch.Tensor  # [C, M, b, r]
    V: torch.Tensor  # [C, M, b, r]


def grouped_bases(Afar, Bfar, M: int, b: int, r: int, G: int | None = None,
                  row_extra=None, col_extra=None) -> H2Bases:
    """Exact (eigen) bases of the far block rows of A, B and of their stacked far block columns."""
    C = Afar.shape[0]
    G = G or C
    r = min(r, b)
    GA, GB = _group_sum(row_gram(Afar, M, b), G), _group_sum(row_gram(Bfar, M, b), G)
    GV = _group_sum(col_gram(Afar, M, b) + col_gram(Bfar, M, b), G)
    if row_extra is not None:
        GA = GA + row_extra[0]
        GB = GB + row_extra[1]
    if col_extra is not None:
        GV = GV + col_extra
    return H2Bases(_expand(top_eig(GA, r), C), _expand(top_eig(GB, r), C), _expand(top_eig(GV, r), C))


def project_far(Xfar: torch.Tensor, U: torch.Tensor, V: torch.Tensor, M: int, b: int) -> torch.Tensor:
    """P_U X_far P_V, blockwise: U[u] U[u]^T X[u, k] V[k] V[k]^T."""
    C, n, _ = Xfar.shape
    Xb = Xfar.reshape(C, M, b, M, b)
    core = torch.einsum("cuir,cuikj,ckjt->cukrt", U, Xb, V)
    return torch.einsum("cuir,cukrt,ckjt->cuikj", U, core, V).reshape(C, n, n)


def cores(Xfar, U, V, M: int, b: int) -> torch.Tensor:
    """S[c, u, k] = U[u]^T X[u, k] V[k] -> [C, M, M, r, r]."""
    C, n, _ = Xfar.shape
    return torch.einsum("cuir,cuikj,ckjt->cukrt", U, Xfar.reshape(C, M, b, M, b), V)


def block_energy(X: torch.Tensor, M: int, b: int) -> torch.Tensor:
    """||X[u, k]||_F^2 per block and channel -> [C, M, M] (one O(N^2) pass)."""
    C, n, _ = X.shape
    return X.reshape(C, M, b, M, b).pow(2).sum((2, 4))


def h2_emulate(A: torch.Tensor, B: torch.Tensor, far, b: int, r: int, G: int | None = None,
               row_extra=None, col_extra=None, return_aux: bool = False):
    """Outgoing Y = A B^T under the flat H^2 far-field approximation with exact grouped bases.

    r >= b reproduces the dense product (every projector is the identity)."""
    C, n, _ = A.shape
    M = n // b
    assert M * b == n
    far = as_far(far, A.device)
    if r >= b or not bool(far.any()):
        Y = A @ B.transpose(-1, -2)
        return (Y, None) if return_aux else Y
    Fm = full_mask(far, b, A.dtype)
    Afar, Bfar = A * Fm, B * Fm
    bs = grouped_bases(Afar, Bfar, M, b, r, G, row_extra, col_extra)
    At = A - Afar + project_far(Afar, bs.UA, bs.V, M, b)
    Bt = B - Bfar + project_far(Bfar, bs.UB, bs.V, M, b)
    Y = At @ Bt.transpose(-1, -2)
    if not return_aux:
        return Y
    aux = dict(bases=bs, Afar=Afar, Bfar=Bfar, At=At, Bt=Bt)
    return Y, aux


def far_residual_energy(Afar, Bfar, bs: H2Bases, M: int, b: int) -> torch.Tensor:
    """Exact residual energy per far block, summed over channels and both operands -> [M, M].

    ||X[u,k] - U U^T X V V^T||_F^2 = ||X[u,k]||_F^2 - ||U^T X[u,k] V||_F^2 (orthonormal U, V):
    one O(N^2) block-norm pass plus O(F r^2) core norms."""
    e = block_energy(Afar, M, b) + block_energy(Bfar, M, b)
    s = cores(Afar, bs.UA, bs.V, M, b).pow(2).sum((-1, -2)) + cores(Bfar, bs.UB, bs.V, M, b).pow(2).sum((-1, -2))
    return (e - s).clamp_min(0).sum(0)


def rel(Y: torch.Tensor, Yref: torch.Tensor) -> float:
    return float(torch.linalg.vector_norm((Y - Yref).double()) / torch.linalg.vector_norm(Yref.double()))


def svd_truncate(X: torch.Tensor, r: int) -> torch.Tensor:
    """Best rank-r approximation per channel (Eckart-Young), float64 SVD."""
    U, S, Vh = torch.linalg.svd(X.double(), full_matrices=False)
    return ((U[..., :r] * S[..., None, :r]) @ Vh[..., :r, :]).to(X.dtype)


def energy_at_rank(X: torch.Tensor, r: int) -> float:
    """Fraction of Frobenius energy captured by the best rank-r approximation (all channels pooled)."""
    S = torch.linalg.svdvals(X.double())
    S2 = S.pow(2)
    return float(S2[..., :r].sum() / S2.sum())


__all__ = ["as_far", "full_mask", "top_eig", "grouped_bases", "project_far", "cores", "block_energy",
           "h2_emulate", "far_residual_energy", "rel", "svd_truncate", "energy_at_rank", "H2Bases",
           "row_gram", "col_gram"]
