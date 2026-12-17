"""v4B: quantics tensor-train (QTT) format for pair matrices and the triangle contraction A B^T.

Folding. For N = 2^L, row i = sum_l i_l 2^(L-l) and column j likewise (most significant bit first).
Site l carries s_l = 2 i_l + j_l in {0, 1, 2, 3}, so A[i, j] = G_1[s_1] G_2[s_2] ... G_L[s_L] with cores
G_l of shape [chi_(l-1), 4, chi_l] (an MPO with physical legs (i_l, j_l)).

Compression. ``tt_svd`` is the sequential truncated SVD (Oseledets). Each unfolding is reduced through
its Gram matrix accumulated in float64 over column blocks of at most 64 MB (fp32 storage), with the singular values
truncated so that the total Frobenius error is <= eps ||A||_F (budget eps / sqrt(L - 1) per step).

Contraction. Y = A B^T is Y[i, j] = sum_k A[i, k] B[j, k]. Site by site,
  Y_l[(a, b), (i_l, j_l), (a', b')] = sum_{k_l} A_l[a, (i_l, k_l), a'] B_l[b, (j_l, k_l), b'],
an exact MPO with bond chi_A chi_B, followed by TT-rounding (QR sweep right-to-left, truncated SVD sweep
left-to-right). Cost O(L chi_A^2 chi_B^2 ... ) for the product and O(L (chi_A chi_B)^3) for the rounding.
At untruncated bonds the result equals the dense product.

Not implemented: cross interpolation (QTCI / TT-cross), which samples O(L chi^2) entries instead of
reading the dense matrix; here every QTT is built from the dense matrix, so N is limited by memory.
"""
from __future__ import annotations

import numpy as np


def fold(A: np.ndarray) -> np.ndarray:
    """N x N matrix -> tensor [4] * L in interleaved (i_l, j_l) order."""
    N = A.shape[0]
    L = int(round(np.log2(N)))
    assert 1 << L == N and A.shape == (N, N)
    T = A.reshape([2] * (2 * L))  # axes i_1..i_L, j_1..j_L
    order = [ax for l in range(L) for ax in (l, L + l)]
    return np.transpose(T, order).reshape([4] * L)


def unfold(T: np.ndarray, L: int) -> np.ndarray:
    T = T.reshape([2] * (2 * L))  # axes i_1, j_1, i_2, j_2, ...
    inv = [2 * l for l in range(L)] + [2 * l + 1 for l in range(L)]
    N = 1 << L
    return np.transpose(T, inv).reshape(N, N)


def tt_svd(A: np.ndarray, eps: float = 1e-4, chi_max: int | None = None, block_entries: int = 1 << 23):
    """QTT cores [chi_(l-1), 4, chi_l] of A with relative Frobenius error <= eps (TT-SVD)."""
    N = A.shape[0]
    L = int(round(np.log2(N)))
    T = fold(A.astype(np.float32))
    norm = float(np.linalg.norm(A.astype(np.float64)))
    delta = eps * norm / np.sqrt(max(L - 1, 1))
    cores = []
    X = T.reshape(4, -1)
    chi = 1
    for l in range(L - 1):
        rows, cols = X.shape
        G = np.zeros((rows, rows))
        step = max(1, block_entries // rows)  # float64 Gram over column blocks of <= 64 MB
        for c0 in range(0, cols, step):
            Xb = X[:, c0:c0 + step].astype(np.float64)
            G += Xb @ Xb.T
        w, U = np.linalg.eigh(G)
        w, U = w[::-1].clip(min=0), U[:, ::-1]
        tail = np.cumsum(w[::-1])[::-1]  # tail[k] = sum_{i >= k} sigma_i^2
        k = int(np.searchsorted(-tail, -delta ** 2))  # smallest k with tail[k] <= delta^2
        k = max(1, k if k > 0 else 1)
        k = min(k, rows, cols, int(np.sum(w > w[0] * 1e-14)) or 1)  # exact rank bound; drop Gram round-off modes
        if chi_max is not None:
            k = min(k, chi_max)
        Uk = U[:, :k].astype(np.float32)
        cores.append(Uk.reshape(chi, 4, k))
        X = (Uk.T @ X).reshape(k * 4, -1)
        chi = k
    cores.append(X.reshape(chi, 4, 1).astype(np.float32))
    return cores


def tt_dense(cores) -> np.ndarray:
    L = len(cores)
    T = cores[0]
    for G in cores[1:]:
        T = np.tensordot(T, G, axes=([-1], [0]))
    return unfold(T.reshape([4] * L), L)


def tt_bytes(cores, itemsize: int = 4) -> int:
    return sum(G.size for G in cores) * itemsize


def tt_round(cores, eps: float = 1e-6, chi_max: int | None = None):
    """TT-rounding: right-to-left QR orthogonalization, then left-to-right truncated SVD."""
    cores = [G.astype(np.float64) for G in cores]
    L = len(cores)
    for l in range(L - 1, 0, -1):
        a, n, b = cores[l].shape
        Q, R = np.linalg.qr(cores[l].reshape(a, n * b).T)
        cores[l] = Q.T.reshape(-1, n, b)
        cores[l - 1] = np.tensordot(cores[l - 1], R.T, axes=([2], [0]))
    norm = np.linalg.norm(cores[0])
    delta = eps * norm / np.sqrt(max(L - 1, 1))
    for l in range(L - 1):
        a, n, b = cores[l].shape
        U, S, Vt = np.linalg.svd(cores[l].reshape(a * n, b), full_matrices=False)
        tail = np.cumsum((S ** 2)[::-1])[::-1]
        k = int(np.searchsorted(-tail, -delta ** 2))
        k = max(1, k if k > 0 else 1)
        if chi_max is not None:
            k = min(k, chi_max)
        cores[l] = U[:, :k].reshape(a, n, k)
        cores[l + 1] = np.tensordot(S[:k, None] * Vt[:k], cores[l + 1], axes=([1], [0]))
    return [G.astype(np.float32) for G in cores]


def mpo_product_abt(ca, cb):
    """Exact QTT cores of Y = A B^T from the QTT cores of A and B (bond chi_A chi_B)."""
    out = []
    for A, B in zip(ca, cb):
        a, _, a2 = A.shape
        b, _, b2 = B.shape
        A5 = A.reshape(a, 2, 2, a2)  # (alpha, i, k, alpha')
        B5 = B.reshape(b, 2, 2, b2)  # (beta, j, k, beta')
        Y = np.einsum("xiky,ujkv->xuijyv", A5, B5)  # sum over k
        out.append(Y.reshape(a * b, 4, a2 * b2))
    return out


def qtt_trimul(ca, cb, eps: float = 1e-6, chi_max: int | None = None):
    return tt_round(mpo_product_abt(ca, cb), eps, chi_max)


def max_bond(cores) -> int:
    return max(G.shape[2] for G in cores)
