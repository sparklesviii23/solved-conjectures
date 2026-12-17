"""Stage 4B: hierarchical H-matrix triangle contraction on a balanced binary cluster tree.

Two products are provided.

* ``HMatrix.matmul_dense``: H-matrix times dense matrix, batched per tree level. Used for
  ``htree_trimul`` (Y = A_H B^T with dense output). Cost O(N^2 (C_sp r log M + C_sp b)).
* ``hh_product``: formatted H x H product with rank-r truncation of every admissible
  output block, returning an H-matrix. Cost O(C_sp^2 r^2 N log^2 N) leading order. The
  recursion visits the block-cluster tree; every visit is a batched operation over channels.

Admissible blocks at level l have size n_l = N_pad / 2^l; dense blocks are b x b leaves.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import torch

from .admissibility import TreePartition

# --------------------------------------------------------------------------- flop counter
FLOPS = {"count": 0}


def _gemm(a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    FLOPS["count"] += 2 * a.shape[0] * a.shape[-2] * a.shape[-1] * b.shape[-1] if a.dim() == 3 else 2 * a.numel() * b.shape[-1]
    return a @ b


# --------------------------------------------------------------------------- compression
def compress_blocks(X: torch.Tensor, r: int, oversample: int = 4, power_iters: int = 1, seed: int = 0):
    """Randomized rank-r factorization of a batch of square blocks X[..., n, n] ~= U W^T."""
    n = X.shape[-1]
    r = min(r, n)
    s = min(r + oversample, n)
    g = torch.Generator().manual_seed(seed)
    om = torch.randn(n, s, generator=g, dtype=torch.float64).to(device=X.device, dtype=X.dtype)
    Y = X @ om
    for _ in range(power_iters):
        Y = torch.linalg.qr(Y).Q
        Y = X @ (X.transpose(-1, -2) @ Y)
    Q = torch.linalg.qr(Y).Q
    Bm = Q.transpose(-1, -2) @ X  # [..., s, n]
    Ub, S, Vh = safe_svd(Bm)
    U = Q @ Ub[..., :r]
    W = (S[..., :r, None] * Vh[..., :r, :]).transpose(-1, -2)
    return U, W


def safe_svd(X: torch.Tensor):
    """Batched SVD; falls back to LAPACK gesvd (QR iteration) when divide-and-conquer fails to converge."""
    try:
        return torch.linalg.svd(X, full_matrices=False)
    except torch.linalg.LinAlgError:
        import scipy.linalg

        Xn = X.detach().cpu().double().numpy()
        out = [scipy.linalg.svd(x, full_matrices=False, lapack_driver="gesvd") for x in Xn.reshape(-1, *Xn.shape[-2:])]
        U, S, Vh = (torch.from_numpy(np.stack([o[i] for o in out])).to(device=X.device, dtype=X.dtype) for i in range(3))
        lead = X.shape[:-2]
        return U.reshape(*lead, *U.shape[-2:]), S.reshape(*lead, S.shape[-1]), Vh.reshape(*lead, *Vh.shape[-2:])


def truncate(U: torch.Tensor, W: torch.Tensor, r: int):
    """Recompress U W^T (rank k) to rank <= r via QR of both factors and an SVD of R_U R_W^T."""
    k = U.shape[-1]
    if k <= r:
        return U, W
    Qu, Ru = torch.linalg.qr(U)
    Qw, Rw = torch.linalg.qr(W)
    core = Ru @ Rw.transpose(-1, -2)
    FLOPS["count"] += 4 * U.shape[-2] * k * k * U.shape[0] + 2 * k ** 3 * U.shape[0]
    Uc, S, Vh = safe_svd(core)
    rr = min(r, S.shape[-1])
    return Qu @ (Uc[..., :rr] * S[..., None, :rr]), Qw @ Vh[..., :rr, :].transpose(-1, -2)


# --------------------------------------------------------------------------- level-batched H-matrix
@dataclass
class HMatrix:
    """Level-batched storage. ``lr[l] = (t_idx, s_idx, U[C, nb, n_l, r], W[C, nb, n_l, r])``;
    ``near = (t_idx, s_idx, D[C, nn, b, b])`` at leaf level."""

    n_pad: int
    b: int
    levels: int
    lr: list = field(default_factory=list)
    near: tuple = ()

    @staticmethod
    def from_dense(X: torch.Tensor, part: TreePartition, r: int, oversample: int = 4,
                   power_iters: int = 1, block_chunk: int = 4096) -> "HMatrix":
        C, n, _ = X.shape
        L, b = part.levels, part.b
        H = HMatrix(n, b, L)
        dev = X.device
        for lev, pairs in enumerate(part.far):
            nc = 1 << lev
            nl = n // nc
            Xv = X.view(C, nc, nl, nc, nl).permute(0, 1, 3, 2, 4)
            t = torch.as_tensor(pairs[:, 0], device=dev)
            s = torch.as_tensor(pairs[:, 1], device=dev)
            Us, Ws = [], []
            step = max(1, block_chunk * b * b // (nl * nl))
            for i in range(0, len(pairs), step):  # memory tiling only
                Ui, Wi = compress_blocks(Xv[:, t[i:i + step], s[i:i + step]], r, oversample, power_iters, seed=lev)
                Us.append(Ui)
                Ws.append(Wi)
            rr = min(r, nl)
            U = torch.cat(Us, 1) if Us else X.new_zeros(C, 0, nl, rr)
            W = torch.cat(Ws, 1) if Ws else X.new_zeros(C, 0, nl, rr)
            H.lr.append((t, s, U, W))
        M = 1 << L
        Xv = X.view(C, M, b, M, b).permute(0, 1, 3, 2, 4)
        t = torch.as_tensor(part.near[:, 0], device=dev)
        s = torch.as_tensor(part.near[:, 1], device=dev)
        H.near = (t, s, Xv[:, t, s])
        return H

    def to_dense(self) -> torch.Tensor:
        t, s, D = self.near
        C = D.shape[0]
        n, b = self.n_pad, self.b
        M = n // b
        out = D.new_zeros(C, M, M, b, b)
        out[:, t, s] = D
        out = out.permute(0, 1, 3, 2, 4).reshape(C, n, n)
        for lev, (t, s, U, W) in enumerate(self.lr):
            if len(t) == 0:
                continue
            nc = 1 << lev
            nl = n // nc
            blk = out.view(C, nc, nl, nc, nl).permute(0, 1, 3, 2, 4)
            blk[:, t, s] = U @ W.transpose(-1, -2)
        return out

    def storage(self) -> int:
        return sum(U.numel() + W.numel() for (_, _, U, W) in self.lr) + self.near[2].numel()

    def matmul_dense(self, X: torch.Tensor, block_chunk: int = 2048) -> torch.Tensor:
        """H @ X for X[C, N_pad, m]; one batched contraction per level (chunked for memory)."""
        C, n, m = X.shape
        b = self.b
        M = n // b
        out = X.new_zeros(C, n, m)
        t, s, D = self.near
        ov = out.view(C, M, b, m)
        Xv = X.view(C, M, b, m)
        step = max(1, block_chunk * b // max(m, 1) * 8)
        for i in range(0, len(t), step):
            ov.index_add_(1, t[i:i + step], _gemm4(D[:, i:i + step], Xv[:, s[i:i + step]]))
        for lev, (t, s, U, W) in enumerate(self.lr):
            if len(t) == 0:
                continue
            nc = 1 << lev
            nl = n // nc
            ov = out.view(C, nc, nl, m)
            Xv = X.view(C, nc, nl, m)
            step = max(1, block_chunk * b * 8 // nl)
            for i in range(0, len(t), step):
                T = _gemm4(W[:, i:i + step].transpose(-1, -2), Xv[:, s[i:i + step]])  # [C, nb, r, m]
                ov.index_add_(1, t[i:i + step], _gemm4(U[:, i:i + step], T))
        return out

    def transpose(self) -> "HMatrix":
        H = HMatrix(self.n_pad, self.b, self.levels)
        H.lr = [(s, t, W, U) for (t, s, U, W) in self.lr]
        t, s, D = self.near
        H.near = (s, t, D.transpose(-1, -2))
        return H


def _gemm4(a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    FLOPS["count"] += 2 * a.shape[0] * a.shape[1] * a.shape[-2] * a.shape[-1] * b.shape[-1]
    return a @ b


def htree_trimul_permuted(A: torch.Tensor, B: torch.Tensor, part: TreePartition, r: int,
                          oversample: int = 4, power_iters: int = 1) -> torch.Tensor:
    """Y = A_H B^T with A compressed hierarchically and B dense (outgoing, leaf order)."""
    H = HMatrix.from_dense(A, part, r, oversample, power_iters)
    return H.matmul_dense(B.transpose(-1, -2).contiguous())


# --------------------------------------------------------------------------- recursive node form
class Node:
    __slots__ = ("kind", "n", "U", "W", "D", "ch")

    def __init__(self, kind, n, U=None, W=None, D=None, ch=None):
        self.kind, self.n, self.U, self.W, self.D, self.ch = kind, n, U, W, D, ch


def to_nodes(H: HMatrix) -> Node:
    """Convert level-batched storage to a 2x2 block tree (views, no copies)."""
    leaves = {}
    for lev, (t, s, U, W) in enumerate(H.lr):
        for i, (tt, ss) in enumerate(zip(t.tolist(), s.tolist())):
            leaves[(lev, tt, ss)] = Node("lr", H.n_pad >> lev, U=U[:, i], W=W[:, i])
    t, s, D = H.near
    for i, (tt, ss) in enumerate(zip(t.tolist(), s.tolist())):
        leaves[(H.levels, tt, ss)] = Node("dense", H.b, D=D[:, i])

    def build(lev, tt, ss):
        if (lev, tt, ss) in leaves:
            return leaves[(lev, tt, ss)]
        ch = [[build(lev + 1, 2 * tt + i, 2 * ss + j) for j in range(2)] for i in range(2)]
        return Node("sub", H.n_pad >> lev, ch=ch)

    return build(0, 0, 0)


def node_dense(x: Node) -> torch.Tensor:
    if x.kind == "dense":
        return x.D
    if x.kind == "lr":
        return x.U @ x.W.transpose(-1, -2)
    rows = [torch.cat([node_dense(x.ch[i][j]) for j in range(2)], -1) for i in range(2)]
    return torch.cat(rows, -2)


def node_T(x: Node) -> Node:
    if x.kind == "dense":
        return Node("dense", x.n, D=x.D.transpose(-1, -2))
    if x.kind == "lr":
        return Node("lr", x.n, U=x.W, W=x.U)
    return Node("sub", x.n, ch=[[node_T(x.ch[j][i]) for j in range(2)] for i in range(2)])


def node_mv(x: Node, X: torch.Tensor) -> torch.Tensor:
    """x @ X for X[C, n, m]."""
    if x.kind == "dense":
        return _gemm(x.D, X)
    if x.kind == "lr":
        return _gemm(x.U, _gemm(x.W.transpose(-1, -2), X))
    h = x.n // 2
    top = node_mv(x.ch[0][0], X[:, :h]) + node_mv(x.ch[0][1], X[:, h:])
    bot = node_mv(x.ch[1][0], X[:, :h]) + node_mv(x.ch[1][1], X[:, h:])
    return torch.cat([top, bot], 1)


def node_mtv(x: Node, X: torch.Tensor) -> torch.Tensor:
    """x^T @ X."""
    if x.kind == "dense":
        return _gemm(x.D.transpose(-1, -2), X)
    if x.kind == "lr":
        return _gemm(x.W, _gemm(x.U.transpose(-1, -2), X))
    h = x.n // 2
    top = node_mtv(x.ch[0][0], X[:, :h]) + node_mtv(x.ch[1][0], X[:, h:])
    bot = node_mtv(x.ch[0][1], X[:, :h]) + node_mtv(x.ch[1][1], X[:, h:])
    return torch.cat([top, bot], 1)


def _lr_of_product(a: Node, c: Node, r: int):
    """Low-rank factors (U, W) of a @ c, where a or c is low rank, or both are subdivided."""
    if a.kind == "lr":
        return a.U, node_mtv(c, a.W)
    if c.kind == "lr":
        return node_mv(a, c.U), c.W
    if a.kind == "dense" and c.kind == "dense":
        P = _gemm(a.D, c.D)
        Uc, S, Vh = safe_svd(P)
        rr = min(r, S.shape[-1])
        return Uc[..., :rr] * S[..., None, :rr], Vh[..., :rr, :].transpose(-1, -2)
    # both subdivided: four child products, then agglomerate
    h = a.n // 2
    blocks = [[None, None], [None, None]]
    for i in range(2):
        for j in range(2):
            U1, W1 = _lr_of_product(a.ch[i][0], c.ch[0][j], r)
            U2, W2 = _lr_of_product(a.ch[i][1], c.ch[1][j], r)
            blocks[i][j] = truncate(torch.cat([U1, U2], -1), torch.cat([W1, W2], -1), r)
    Cn = a.U.shape[0] if a.U is not None else blocks[0][0][0].shape[0]
    dt, dev = blocks[0][0][0].dtype, blocks[0][0][0].device
    Us, Ws = [], []
    for i in range(2):
        for j in range(2):
            U, W = blocks[i][j]
            k = U.shape[-1]
            Ub = torch.zeros(Cn, 2 * h, k, dtype=dt, device=dev)
            Wb = torch.zeros(Cn, 2 * h, k, dtype=dt, device=dev)
            Ub[:, i * h:(i + 1) * h] = U
            Wb[:, j * h:(j + 1) * h] = W
            Us.append(Ub)
            Ws.append(Wb)
    return truncate(torch.cat(Us, -1), torch.cat(Ws, -1), r)


def _add_lr(t: Node, U: torch.Tensor, W: torch.Tensor, r: int):
    if t.kind == "lr":
        t.U, t.W = truncate(torch.cat([t.U, U], -1), torch.cat([t.W, W], -1), r)
    elif t.kind == "dense":
        t.D = t.D + _gemm(U, W.transpose(-1, -2))
    else:
        h = t.n // 2
        for i in range(2):
            for j in range(2):
                _add_lr(t.ch[i][j], U[:, i * h:(i + 1) * h], W[:, j * h:(j + 1) * h], r)


def _muladd(t: Node, a: Node, c: Node, r: int):
    """t += a @ c with formatted rank-r truncation."""
    if t.kind == "dense":
        t.D = t.D + _gemm(node_dense(a), node_dense(c))
    elif t.kind == "lr":
        U, W = _lr_of_product(a, c, r)
        t.U, t.W = truncate(torch.cat([t.U, U], -1), torch.cat([t.W, W], -1), r)
    elif a.kind == "sub" and c.kind == "sub":
        for i in range(2):
            for j in range(2):
                for k in range(2):
                    _muladd(t.ch[i][j], a.ch[i][k], c.ch[k][j], r)
    else:
        U, W = _lr_of_product(a, c, r)
        _add_lr(t, U, W, r)


def _zero_like(x: Node, C: int, dtype, device) -> Node:
    if x.kind == "dense":
        return Node("dense", x.n, D=torch.zeros(C, x.n, x.n, dtype=dtype, device=device))
    if x.kind == "lr":
        z = torch.zeros(C, x.n, 0, dtype=dtype, device=device)
        return Node("lr", x.n, U=z, W=z.clone())
    return Node("sub", x.n, ch=[[_zero_like(x.ch[i][j], C, dtype, device) for j in range(2)] for i in range(2)])


def hh_product(A: HMatrix, B: HMatrix, r: int, transpose_b: bool = True) -> Node:
    """Formatted H-matrix product A B^T (or A B) in H format, every admissible block truncated to rank r."""
    a = to_nodes(A)
    c = to_nodes(B)
    if transpose_b:
        c = node_T(c)
    D = A.near[2]
    out = _zero_like(a, D.shape[0], D.dtype, D.device)
    _muladd(out, a, c, r)
    return out


def htree_hh_trimul_permuted(A: torch.Tensor, B: torch.Tensor, part: TreePartition, r: int,
                             oversample: int = 4, power_iters: int = 1, dense_out: bool = True):
    HA = HMatrix.from_dense(A, part, r, oversample, power_iters)
    HB = HMatrix.from_dense(B, part, r, oversample, power_iters)
    Y = hh_product(HA, HB, r)
    return node_dense(Y) if dense_out else Y


def htree_trimul(A: torch.Tensor, B: torch.Tensor, layout, part: TreePartition, r: int = 16,
                 direction: str = "outgoing", mode: str = "h_dense", **kw) -> torch.Tensor:
    """Original-order wrapper. ``mode``: "h_dense" (A_H B^T) or "hh" (formatted H x H)."""
    if direction == "incoming":
        A, B = A.transpose(-1, -2), B.transpose(-1, -2)
    Ap, Bp = layout.permute(A), layout.permute(B)
    if mode == "h_dense":
        Y = htree_trimul_permuted(Ap, Bp, part, r, **kw)
    elif mode == "hh":
        Y = htree_hh_trimul_permuted(Ap, Bp, part, r, **kw)
    else:
        raise ValueError(mode)
    return layout.unpermute(Y)


def node_storage(x: Node) -> int:
    if x.kind == "dense":
        return x.D[0].numel()
    if x.kind == "lr":
        return x.U[0].numel() + x.W[0].numel()
    return sum(node_storage(x.ch[i][j]) for i in range(2) for j in range(2))


__all__ = ["HMatrix", "htree_trimul", "hh_product", "node_dense", "truncate", "compress_blocks", "FLOPS", "np"]
