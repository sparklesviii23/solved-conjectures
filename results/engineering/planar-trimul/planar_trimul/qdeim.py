"""Bridge 1: oversampled QDEIM skeletons for entrywise maps of compressed far blocks.

For a far block X[u, v] (any channel c of group g) whose *output* lies in span(Q_{g,u}) x span(Q_{g,v}),
the r x r core of Phi(X)[u, v] is recovered from Phi evaluated on the p x p skeleton (I_u, I_v):

    S_out = P_{g,u} Phi(X)[I_u, I_v] P_{g,v}^T,     E_{g,u} = Q_{g,u}[I_u, :],   P_{g,u} = E_{g,u}^+.

Since P E = I_r, this is exact whenever Phi(X)[u, v] = Q_u S Q_v^T (Theorem 1 of RESULTS_V3.md);
otherwise the error is at most ||P_u|| ||P_v|| times the best-approximation error in the bases.
The input X is evaluated at (I_u, I_v) exactly from its own representation, so the pivots may come
from the output bases. All channels share one pivot set per cluster: LayerNorm and the projections
mix every channel at the same (i, j), so the skeleton must be aligned across channels.

With r = p = b the pivots are all rows, E = Q is orthogonal and P = Q^T: the map is exact.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import scipy.linalg


@dataclass
class Skeleton:
    pivots: np.ndarray  # int64 [M, p] row indices inside each leaf (real rows only)
    E: np.ndarray  # [G, M, p, r]
    P: np.ndarray  # [G, M, r, p]
    kappa: np.ndarray  # [G, M] condition numbers of E
    guard_added: int  # pivots appended by the conditioning guard


def select_pivots(Q: np.ndarray, real: np.ndarray, p: int, weights: np.ndarray | None = None,
                  kappa_max: float = 10.0) -> tuple[np.ndarray, int]:
    """QDEIM pivots per cluster: CPQR of the weighted concatenation W_u^T = [w_g Q_{g,u}]^T.

    Q: [G, M, b, r]; real: [M, b] (1 for real rows). Rows beyond the first p of the CPQR order are
    appended while some group's E has condition number above ``kappa_max`` (greedy guard). Every
    cluster returns the same number of pivots (the maximum over clusters), taken in CPQR order,
    so the result is a dense [M, p_eff] array. Padding rows are never selected."""
    G, M, b, r = Q.shape
    w = np.ones(G) if weights is None else np.asarray(weights, float)
    orders, need = [], []
    added = 0
    for u in range(M):  # M small CPQRs of b x (G r) matrices
        ridx = np.flatnonzero(real[u] > 0)
        W = np.concatenate([w[g] * Q[g, u][ridx] for g in range(G)], 1)  # [n_real, G r]
        _, _, piv = scipy.linalg.qr(W.T, mode="economic", pivoting=True)
        order = ridx[piv]
        k = min(p, len(ridx))
        while k < len(ridx):
            kap = max(np.linalg.cond(Q[g, u][order[:k]]) for g in range(G))
            if kap <= kappa_max:
                break
            k += 1
            added += 1
        orders.append(order)
        need.append(k)
    p_eff = max(need)
    piv = np.zeros((M, p_eff), dtype=np.int64)
    for u, order in enumerate(orders):
        if len(order) >= p_eff:
            piv[u] = order[:p_eff]
        else:  # fewer real rows than p_eff: repeat the last pivot (duplicated rows; least squares unaffected)
            piv[u] = np.r_[order, np.full(p_eff - len(order), order[-1])]
    return piv, added


def skeleton_operators(Q: np.ndarray, piv: np.ndarray, damping: float = 0.0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """E = Q[g, u, I_u, :] and P = (E^T E + damping I)^{-1} E^T (the pseudoinverse for damping = 0)."""
    G, M, b, r = Q.shape
    E = np.take_along_axis(Q, piv[None, :, :, None].repeat(G, 0).repeat(r, 3), axis=2)  # [G, M, p, r]
    Et = np.swapaxes(E, -1, -2).astype(np.float64)
    gram = Et @ E.astype(np.float64)
    sv = np.linalg.svd(E.astype(np.float64), compute_uv=False)
    smin = sv[..., -1]
    kappa = np.where(smin > 1e-12, sv[..., 0] / np.maximum(smin, 1e-300), np.inf)
    zero_col = np.diagonal(gram, axis1=-2, axis2=-1) < 1e-12  # zero basis columns (rank-deficient clusters)
    reg = damping * np.eye(r) + np.einsum("...i,ij->...ij", zero_col.astype(float), np.eye(r))
    P = np.linalg.solve(gram + reg, Et)
    return E.astype(np.float32), P.astype(np.float32), kappa


def build_skeleton(Q: np.ndarray, real: np.ndarray, p: int, weights=None, kappa_max: float = 10.0,
                   damping: float = 0.0) -> Skeleton:
    piv, added = select_pivots(Q, real, p, weights, kappa_max)
    E, P, kappa = skeleton_operators(Q, piv, damping)
    return Skeleton(piv, E, P, kappa, added)
