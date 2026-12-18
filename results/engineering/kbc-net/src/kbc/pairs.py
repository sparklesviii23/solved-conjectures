"""Pair tensors Z = S_nbr + U V^T in O(N) memory, stored by their values on a fixed support.

Support (p pivots I, K neighbour slots):  H in R^{N x (2p + K) x C}
  H[i, q]          = B[i, I_q]          pivot columns of the smooth background B = U V^T
  H[i, p + q]      = B[I_q, i]          pivot rows of the background
  H[i, 2p + m]     = Z[i, nbr[i, m]]    full value on every active edge (background + sparse part)
An entrywise map Phi acts on H directly. The factors follow from the cross (shared pivots I = J):
  U = B[:, I] M^+,  V = B[I, :]^T,  M = B[I, I]   (Law 2; M^+ is a ridge pseudoinverse)
and the sparse part is the exact residual S = Z_edge - (U V^T)_edge, so S + U V^T equals Phi(Z) on every
active edge by construction, and equals it everywhere when p = N.

Triangle product (Law 1), Y = A B^T:
  Y = S_A * S_B + (S_A V_B + U_A (V_A^T V_B)) U_B^T + U_A (S_B V_A)^T,
a rank-2p background plus a sparse x sparse part on the active edges (fill-in outside the active edges is
dropped). The rank-2p background is returned on the cross, which is its rank-p recompression.
The incoming product sum_k A_ki B_kj is the outgoing product of the transposed pair tensors.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

from dataclasses import dataclass

import mlx.core as mx

from . import kernels as Kn
from .kernels import spd_inverse


@dataclass
class Support:
    """Active edges and triangle table. `arrays` / `Support(*arrays)` convert to and from a flat list."""
    piv: mx.array                 # (p,) pivot vertices
    nbr: mx.array                 # (N, K) neighbour ids (0 where not valid)
    valid: mx.array               # (N, K) bool, symmetric: i -> j valid iff j -> i valid
    rev: mx.array                 # (N, K) slot of i in the row of nbr[i, m]
    tri_a: mx.array               # (N, K, Kt) slot n of the shared partner k in row i
    tri_b: mx.array               # (N, K, Kt) slot of the same k in row j = nbr[i, m]
    tri_v: mx.array               # (N, K, Kt) bool
    slot: mx.array                # (N, K, K) slot of nbr[i, n] in row nbr[i, m], -1 if absent
    inc: mx.array                 # (N, K, K) bool, the selected partners

    @property
    def N(self):
        return self.nbr.shape[0]

    @property
    def K(self):
        return self.nbr.shape[1]

    @property
    def p(self):
        return self.piv.shape[0]

    def arrays(self):
        return [self.piv, self.nbr, self.valid, self.rev, self.tri_a, self.tri_b, self.tri_v, self.slot, self.inc]


NODE_CHUNK = 2048


def build_support(piv, nbr, valid, Kt: int = 8) -> Support:
    """Symmetrise the edge list and build the rectangular triangle incidence table (O(N K^3))."""
    N, K = nbr.shape
    nbr = mx.where(valid, nbr, 0).astype(mx.int32)
    slots = mx.arange(K, dtype=mx.int32)

    def back(i0, i1):
        nj = mx.where(valid[nbr[i0:i1]], nbr[nbr[i0:i1]], -1)                       # (n, K, K)
        hit = nj == mx.arange(i0, i1, dtype=mx.int32)[:, None, None]
        return mx.argmax(hit, axis=-1).astype(mx.int32), hit.any(-1) & valid[i0:i1]

    def tri(i0, i1, ok):
        nb = nbr[i0:i1]
        nj = mx.where(ok[nb], nbr[nb], -1)                                          # (n, K, K')
        eq = (nj[:, :, None, :] == nb[:, None, :, None]) & ok[i0:i1][:, None, :, None]   # (n, K, K_n, K')
        inc = eq.any(-1) & ok[i0:i1][:, :, None]
        s = mx.where(inc, mx.argmax(eq, axis=-1).astype(mx.int32), -1)
        inc = inc & (mx.cumsum(inc.astype(mx.int32), axis=-1) <= Kt)
        key = mx.where(inc, slots, slots + K)
        ta = mx.argsort(key, axis=-1)[..., :Kt].astype(mx.int32)
        return s, inc, ta, mx.take_along_axis(s, ta, axis=-1), mx.take_along_axis(inc, ta, axis=-1)

    cuts = [(a, min(N, a + NODE_CHUNK)) for a in range(0, N, NODE_CHUNK)]
    parts = [back(*c) for c in cuts]
    rev, ok = (mx.concatenate([q[k] for q in parts]) for k in (0, 1))
    if len(cuts) > 1:
        mx.eval(rev, ok)
    parts = []
    for c in cuts:
        parts.append(tri(*c, ok))
        if len(cuts) > 1:
            mx.eval(*parts[-1])
    s, inc, ta, tb, tv = (mx.concatenate([q[k] for q in parts]) if len(cuts) > 1 else parts[0][k] for k in range(5))
    return Support(piv, mx.where(ok, nbr, 0), ok, rev, ta, tb, tv, s, inc)


def transpose(H, sup: Support):
    """Values of Z^T on the same support."""
    p = sup.p
    E = H[:, 2 * p:]
    Et = Kn.edge_transpose(E, sup.nbr, sup.rev, sup.valid[..., None].astype(mx.float32))
    return mx.concatenate([H[:, p:2 * p], H[:, :p], Et], axis=1)


def ridge_pinv(M, eps_rel: float, refine: int = 1):
    """Ridge pseudoinverse (M^T M + eps I)^{-1} M^T of a batch (c, p, p), eps = eps_rel tr(M^T M) / p.

    Each refinement X <- X (2 I - M X) is one more step of iterated Tikhonov regularisation. The inverse is
    computed without a derivative; one Newton step 2 X0 - X0 A X0 restores the exact first derivative."""
    p = M.shape[-1]
    Mt = M.swapaxes(-1, -2)
    A = Mt @ M
    tr = mx.diagonal(A, axis1=-2, axis2=-1).sum(-1)[..., None, None] / p
    A = A + (eps_rel * tr + 1e-12) * mx.eye(p)
    X0 = spd_inverse(mx.stop_gradient(A))
    X = (2.0 * X0 - X0 @ (A @ X0)) @ Mt
    for _ in range(refine):
        X = 2.0 * X - X @ (M @ X)
    return X


def factors(H, sup: Support, eps_rel: float, refine: int = 1):
    """Channel-first factors (U, V), each (C, N, p), and the exact residual S (C, N, K) on the active edges."""
    p = sup.p
    Hc = H.transpose(2, 0, 1)
    C, R, E = Hc[..., :p], Hc[..., p:2 * p], Hc[..., 2 * p:]
    U = C @ ridge_pinv(C[:, sup.piv], eps_rel, refine)
    S = (E - edge_dot(U, R, sup)) * sup.valid
    return U, R, S


def edge_dot(U, V, sup: Support):
    """(U V^T)_{i, nbr[i, m]} on the active edges, zero elsewhere: (C, N, K)."""
    return Kn.edge_dot(U, V, sup.nbr, sup.rev, sup.valid.astype(mx.float32))


def sparse_lowrank(S, V, sup: Support):
    """(S V)_{i, r} = sum_m S[i, m] V[nbr[i, m], r]: (C, N, p)."""
    return Kn.sparse_lowrank(S, V, sup.nbr, sup.rev, sup.valid.astype(mx.float32))


def triangle_product(a, b, sup: Support, eps_rel: float, refine: int = 1):
    """Values of Y = A B^T on the support, from the values of A and B on the support (N, 2p + K, C)."""
    c = a.shape[-1]
    U, V, S = factors(mx.concatenate([a, b], axis=-1), sup, eps_rel, refine)
    Ua, Ub, Va, Vb, Sa, Sb = U[:c], U[c:], V[:c], V[c:], S[:c], S[c:]
    SV = sparse_lowrank(S, mx.concatenate([Vb, Va]), sup)
    P = mx.concatenate([SV[:c] + Ua @ (Va.swapaxes(-1, -2) @ Vb), Ua], axis=-1)
    Q = mx.concatenate([Ub, SV[c:]], axis=-1)
    cols = P @ Q[:, sup.piv].swapaxes(-1, -2)
    rows = Q @ P[:, sup.piv].swapaxes(-1, -2)
    ss = Kn.tri_dot(Sa, Sb, sup.nbr, sup.rev, sup.valid, sup.tri_a, sup.tri_b, sup.tri_v, sup.slot, sup.inc)
    E = (edge_dot(P, Q, sup) + ss) * sup.valid
    return mx.concatenate([cols, rows, E], axis=-1).transpose(1, 2, 0)


def to_dense(H, sup: Support, eps_rel: float, refine: int = 1):
    """Explicit N x N x C tensor (tests only)."""
    U, V, S = factors(H, sup, eps_rel, refine)
    Z = (U @ V.swapaxes(-1, -2)).transpose(1, 2, 0)
    i = mx.broadcast_to(mx.arange(sup.N)[:, None], sup.nbr.shape)
    add = mx.zeros_like(Z).at[i, sup.nbr].add(S.transpose(1, 2, 0))
    return Z + add
