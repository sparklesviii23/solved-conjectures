"""Stage 5B: Triton kernels for CUDA, with PyTorch reference implementations.

Two fused kernels cover the parts of the flat H^2 contraction that are not plain GEMMs:

1. ``near_field_kernel``: block-sparse term 1. One program per (channel, near triple
   (u, v, k)). It accumulates the b x b tile A[u, k] B[v, k]^T in registers with
   ``tl.dot`` over K-slices and adds it into Y[u, v] with ``tl.atomic_add``.
2. ``far_expand_kernel``: term 4 expansion. One program per (channel, u, v). It loads
   U_A[u] (b x r), Core[u, v] (r x r) and U_B[v] (b x r) and adds U_A Core U_B^T into
   the output tile, so the M^2 b^2 r intermediate never reaches global memory.

The core product sum_k S_A[u, k] S_B[v, k]^T is one dense (M r) x (M r) GEMM and is left
to cuBLAS. ``tl.dot`` needs tile sides >= 16, so r is zero-padded to a multiple of 16.

Triton has no macOS build. On machines without CUDA the ``*_reference`` functions run;
they define the exact semantics the kernels must reproduce.
"""
from __future__ import annotations

import torch

try:  # pragma: no cover - exercised only on CUDA hosts
    import triton
    import triton.language as tl

    HAVE_TRITON = True
except ImportError:
    HAVE_TRITON = False


# ----------------------------------------------------------------------------- references
def near_triples(nidx: torch.Tensor, nval: torch.Tensor) -> torch.Tensor:
    """int64[T, 3] of (u, v, k) with u, v in N(k): the support of term 1."""
    M, d = nidx.shape
    k = torch.arange(M, device=nidx.device)[:, None, None].expand(M, d, d)
    u = nidx[:, :, None].expand(M, d, d)
    v = nidx[:, None, :].expand(M, d, d)
    ok = (nval[:, :, None] * nval[:, None, :]) > 0
    return torch.stack([u[ok], v[ok], k[ok]], 1)


def near_field_reference(A: torch.Tensor, B: torch.Tensor, triples: torch.Tensor, b: int) -> torch.Tensor:
    C, n, _ = A.shape
    M = n // b
    Ab = A.view(C, M, b, M, b).permute(0, 1, 3, 2, 4)
    Bb = B.view(C, M, b, M, b).permute(0, 1, 3, 2, 4)
    u, v, k = triples.unbind(1)
    tiles = Ab[:, u, k] @ Bb[:, v, k].transpose(-1, -2)  # [C, T, b, b]
    out = A.new_zeros(M * M, C, b, b)
    out.index_add_(0, u * M + v, tiles.transpose(0, 1))
    return out.view(M, M, C, b, b).permute(2, 0, 3, 1, 4).reshape(C, n, n)


def far_expand_reference(UA: torch.Tensor, core: torch.Tensor, UB: torch.Tensor) -> torch.Tensor:
    """UA, UB: [C, M, b, r]; core: [C, M, r, M, r] -> [C, M b, M b]."""
    C, M, b, r = UA.shape
    Y = torch.einsum("cuir,curvq,cvjq->cuivj", UA, core, UB)
    return Y.reshape(C, M * b, M * b)


# ----------------------------------------------------------------------------- kernels
if HAVE_TRITON:  # pragma: no cover

    @triton.jit
    def near_field_kernel(A, B, Y, TRI, n, T, BLK: tl.constexpr, BK: tl.constexpr):
        """grid = (T, C). A, B, Y: contiguous [C, n, n] float32; TRI: int64[T, 3]."""
        t = tl.program_id(0)
        c = tl.program_id(1)
        u = tl.load(TRI + 3 * t + 0)
        v = tl.load(TRI + 3 * t + 1)
        k = tl.load(TRI + 3 * t + 2)
        base = c.to(tl.int64) * n * n
        rows = tl.arange(0, BLK)
        acc = tl.zeros((BLK, BLK), dtype=tl.float32)
        for kk in range(0, BLK, BK):
            cols = kk + tl.arange(0, BK)
            a = tl.load(A + base + (u * BLK + rows)[:, None] * n + (k * BLK + cols)[None, :])
            bt = tl.load(B + base + (v * BLK + rows)[:, None] * n + (k * BLK + cols)[None, :])
            acc += tl.dot(a, tl.trans(bt), allow_tf32=False)
        ptr = Y + base + (u * BLK + rows)[:, None] * n + (v * BLK + rows)[None, :]
        tl.atomic_add(ptr, acc)

    @triton.jit
    def far_expand_kernel(UA, CORE, UB, Y, M, n, BLK: tl.constexpr, R: tl.constexpr):
        """grid = (M, M, C). UA, UB: [C, M, BLK, R]; CORE: [C, M, R, M, R]; Y: [C, n, n] (+=)."""
        u = tl.program_id(0)
        v = tl.program_id(1)
        c = tl.program_id(2).to(tl.int64)
        i = tl.arange(0, BLK)
        q = tl.arange(0, R)
        ua = tl.load(UA + ((c * M + u) * BLK + i)[:, None] * R + q[None, :])
        ub = tl.load(UB + ((c * M + v) * BLK + i)[:, None] * R + q[None, :])
        core = tl.load(CORE + (((c * M + u) * R + q)[:, None] * M + v) * R + q[None, :])
        tmp = tl.dot(ua, core, allow_tf32=False)
        tile = tl.dot(tmp, tl.trans(ub), allow_tf32=False)
        ptr = Y + c * n * n + (u * BLK + i)[:, None] * n + (v * BLK + i)[None, :]
        tl.store(ptr, tl.load(ptr) + tile)


def near_field(A: torch.Tensor, B: torch.Tensor, triples: torch.Tensor, b: int, bk: int = 32) -> torch.Tensor:
    if not (HAVE_TRITON and A.is_cuda):
        return near_field_reference(A, B, triples, b)
    C, n, _ = A.shape  # pragma: no cover
    Y = torch.zeros_like(A)
    near_field_kernel[(triples.shape[0], C)](A.contiguous(), B.contiguous(), Y, triples.contiguous(), n,
                                             triples.shape[0], BLK=b, BK=min(bk, b))
    return Y


def far_expand(UA: torch.Tensor, core: torch.Tensor, UB: torch.Tensor, Y: torch.Tensor | None = None) -> torch.Tensor:
    C, M, b, r = UA.shape
    if not (HAVE_TRITON and UA.is_cuda):
        out = far_expand_reference(UA, core, UB)
        return out if Y is None else Y + out
    rp = max(16, -(-r // 16) * 16)  # pragma: no cover
    pad = rp - r
    UAp = torch.nn.functional.pad(UA, (0, pad)).contiguous()
    UBp = torch.nn.functional.pad(UB, (0, pad)).contiguous()
    cp = torch.nn.functional.pad(core, (0, pad, 0, 0, 0, pad)).contiguous()
    Y = torch.zeros(C, M * b, M * b, device=UA.device, dtype=UA.dtype) if Y is None else Y.contiguous()
    far_expand_kernel[(M, M, C)](UAp, cp, UBp, Y, M, M * b, BLK=b, R=rp)
    return Y
