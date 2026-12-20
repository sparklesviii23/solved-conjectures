"""Component 3: O(N log N) multipole field on a Morton-ordered tree (expansion order p = 2).

Kernel (softened Coulomb, smooth and radial):

    G(r) = (|r|^2 + eps^2)^(-1/2),   phi_h(y_i) = sum_{j != i} q_jh G(y_i - y_j),   h = 1..H.

Tree. Points start in the 3D Morton (Z-order) order of their principal coordinates. Each binary
level then re-sorts every cell along the widest axis of its bounding box and cuts it at the count
boundary of its two children (a count-balanced k-d split; three binary levels play the part of one
octree level). Every leaf holds ceil(N/2^L) or floor(N/2^L) points; cell c at level l is the
contiguous run of leaves [c 2^(L-l), (c+1) 2^(L-l)). Count cuts of the plain Morton order were
measured first and rejected: a cut can join two distant octants, the cells are not compact, and at
N = 16384 the direct near field held 25% of all N^2 pairs.

Interaction lists. A simultaneous dual-tree descent from (root, root) labels a cell pair (A, B)
well separated when r_A + r_B < theta |c_A - c_B| (c = centroid, r = max distance to centroid).
Well-separated pairs go to the M2L list of their level, leaf pairs that are not separated go to the
P2P list, all other pairs split into 4 child pairs.

Expansions (Cartesian, about centroids). Source moments: Q = sum q, D = sum q s, S = sum q s s^T
with s = x - c_B. With R = c_A - c_B and the derivative tensors g_n = grad^n G(R):

    L0     = Q g - D_i g_i + 1/2 S_ij g_ij
    L1_k   = Q g_k - D_i g_ik + 1/2 S_ij g_ijk
    L2_kl  = 1/2 (Q g_kl - D_i g_ikl + 1/2 S_ij g_ijkl)
    phi(y) = L0 + L1 . t + t^T L2 t,   grad phi(y) = L1 + 2 L2 t,   t = y - c_A.

Moments of every level are formed directly from the points of the cell (a reshape and a sum), and
every point evaluates the local expansion of its ancestor at every level, so no M2M / L2L shifts are
needed. Each level costs O(N); there are L = O(log N) levels: O(N log N) work, O(N) memory per level.

Invariance. The tree is built on the principal coordinates Y = (X - mu) V of the input (V from the
covariance eigenvectors, signs fixed by the third moment). Y does not change under a rigid motion of
X, so the tree, the lists and the result transform exactly with the input (SE(3) equivariance of the
field up to floating-point rounding).

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

from dataclasses import dataclass

import mlx.core as mx
import numpy as np

EPS = 1.0
THETA = 0.5
N_LEAF = 32


# --------------------------------------------------------------------------- principal frame
def principal_frame(X: np.ndarray):
    """Centroid mu, principal axes V (columns, descending variance, third-moment sign) and variances."""
    X = np.asarray(X, dtype=np.float64)
    mu = X.mean(0)
    Xc = X - mu
    C = Xc.T @ Xc / max(len(X), 1)
    w, V = np.linalg.eigh(C)
    o = np.argsort(-w)
    w, V = w[o], V[:, o]
    s = np.sign(((Xc @ V) ** 3).sum(0))
    s[s == 0] = 1.0
    return mu, V * s, w


# --------------------------------------------------------------------------- Morton order
def _spread(v):
    v = v.astype(np.int64) & 0x3FF
    v = (v | (v << 16)) & 0x30000FF
    v = (v | (v << 8)) & 0x300F00F
    v = (v | (v << 4)) & 0x30C30C3
    v = (v | (v << 2)) & 0x9249249
    return v


def morton_order(Y: np.ndarray) -> np.ndarray:
    """Stable argsort of the 30-bit Morton codes of Y (N, 3) in its bounding cube."""
    lo = Y.min(0)
    span = float((Y.max(0) - lo).max()) + 1e-12
    q = np.clip(((Y - lo) / span * 1023.0).astype(np.int64), 0, 1023)
    code = _spread(q[:, 0]) | (_spread(q[:, 1]) << 1) | (_spread(q[:, 2]) << 2)
    return np.argsort(code, kind="stable")


# --------------------------------------------------------------------------- tree
def kd_order(Y: np.ndarray, L: int, counts: np.ndarray) -> np.ndarray:
    """Morton order refined by L levels of count-balanced splits along the widest cell axis."""
    N = len(Y)
    order = morton_order(Y)
    nl = 2 ** L
    bounds = np.concatenate([[0], np.cumsum(counts)])
    for l in range(L):
        per = nl // 2 ** l
        cell_start = bounds[np.arange(2 ** l) * per]
        cell_of = np.searchsorted(cell_start, np.arange(N), side="right") - 1
        P = Y[order]
        lo = np.full((2 ** l, 3), np.inf)
        hi = np.full((2 ** l, 3), -np.inf)
        np.minimum.at(lo, cell_of, P)
        np.maximum.at(hi, cell_of, P)
        axis = np.argmax(hi - lo, axis=1)
        key = P[np.arange(N), axis[cell_of]]
        order = order[np.lexsort((key, cell_of))]
    return order


@dataclass
class Forest:
    """B trees with identical shape (same N): leaf slots and interaction lists in global indices."""
    B: int
    N: int
    L: int
    ls: int                      # slots per leaf
    slots: np.ndarray            # (B * 2^L, ls) global point index b*N + i, or -1 for padding
    inv: np.ndarray              # (B * N,) slot position of each point
    far: list                    # per level l: (tgt, src) arrays of global cell indices (b*2^l + c)
    near: tuple                  # (tgt, src) global leaf indices
    order: np.ndarray            # (B, N) Morton order of each tree


def tree_shape(N: int, n_leaf: int = N_LEAF):
    L = max(0, int(np.ceil(np.log2(max(N / n_leaf, 1.0)))))
    nl = 2 ** L
    return L, nl, int(np.ceil(N / nl))


def _cell_geometry(Y, slots, level, L):
    cells = slots.reshape(2 ** level, -1)
    m = cells >= 0
    P = Y[np.where(m, cells, 0)]
    cnt = m.sum(1, keepdims=True)
    c = (P * m[..., None]).sum(1) / cnt
    r = np.sqrt((((P - c[:, None]) ** 2).sum(-1) * m).max(1))
    return c, r


def _dual_traversal(Y, slots, L, theta):
    geo = [_cell_geometry(Y, slots, l, L) for l in range(L + 1)]
    far = []
    t = np.zeros(1, np.int64)
    s = np.zeros(1, np.int64)
    near = (np.zeros(0, np.int64), np.zeros(0, np.int64))
    for l in range(L + 1):
        c, r = geo[l]
        d = np.linalg.norm(c[t] - c[s], axis=1)
        ok = (t != s) & (r[t] + r[s] < theta * d)
        far.append((t[ok], s[ok]))
        t, s = t[~ok], s[~ok]
        if l == L:
            near = (t, s)
            break
        t = (2 * t[:, None] + np.array([0, 0, 1, 1])[None]).ravel()
        s = (2 * s[:, None] + np.array([0, 1, 0, 1])[None]).ravel()
    return far, near


def build_forest(Ys: np.ndarray, n_leaf: int = N_LEAF, theta: float = THETA) -> Forest:
    """Ys: (B, N, 3) principal coordinates (float64). One Morton tree per batch element."""
    Ys = np.asarray(Ys, dtype=np.float64)
    B, N, _ = Ys.shape
    L, nl, ls = tree_shape(N, n_leaf)
    base, extra = divmod(N, nl)
    counts = base + (np.arange(nl) < extra)
    starts = np.concatenate([[0], np.cumsum(counts)[:-1]])
    leaf_of = np.repeat(np.arange(nl), counts)
    col = np.arange(N) - starts[leaf_of]
    slots_all, inv_all, orders = [], [], []
    far_all = [[[], []] for _ in range(L + 1)]
    near_t, near_s = [], []
    for b in range(B):
        order = kd_order(Ys[b], L, counts)
        slots = -np.ones((nl, ls), np.int64)
        slots[leaf_of, col] = order
        far, near = _dual_traversal(Ys[b], slots, L, theta)
        inv = np.empty(N, np.int64)
        inv[order] = (b * nl + leaf_of) * ls + col
        g = np.where(slots >= 0, slots + b * N, -1)
        slots_all.append(g)
        inv_all.append(inv)
        orders.append(order)
        for l in range(L + 1):
            far_all[l][0].append(far[l][0] + b * 2 ** l)
            far_all[l][1].append(far[l][1] + b * 2 ** l)
        near_t.append(near[0] + b * nl)
        near_s.append(near[1] + b * nl)
    far_out = [(np.concatenate(a), np.concatenate(s)) for a, s in far_all]
    return Forest(B, N, L, ls, np.concatenate(slots_all), np.concatenate(inv_all), far_out,
                  (np.concatenate(near_t), np.concatenate(near_s)), np.stack(orders))


def forest_stats(f: Forest) -> dict:
    n_far = sum(len(t) for t, _ in f.far)
    return dict(levels=f.L, leaf_slots=f.ls, m2l_pairs=int(n_far), p2p_pairs=int(len(f.near[0])),
                p2p_interactions=int(len(f.near[0]) * f.ls * f.ls))


# --------------------------------------------------------------------------- kernel derivatives
def _radial(rho):
    """f(rho) = rho^-1/2 and its first four derivatives in rho."""
    r1 = mx.rsqrt(rho)
    inv = 1.0 / rho
    f0 = r1
    f1 = -0.5 * r1 * inv
    f2 = 0.75 * r1 * inv * inv
    f3 = -1.875 * r1 * inv * inv * inv
    f4 = 6.5625 * r1 * inv * inv * inv * inv
    return f0, f1, f2, f3, f4


_I3 = None


def derivative_tensors(R, eps=EPS):
    """g_n = grad^n G at R (P, 3) for n = 0..4 with G = (|R|^2 + eps^2)^(-1/2)."""
    global _I3
    if _I3 is None:
        _I3 = mx.eye(3)
    I = _I3
    rho = (R * R).sum(-1) + eps * eps
    f0, f1, f2, f3, f4 = _radial(rho)
    e = lambda a, k: a.reshape(a.shape + (1,) * k)  # noqa: E731
    RR = R[:, :, None] * R[:, None, :]
    RRR = RR[..., None] * R[:, None, None, :]
    RRRR = RRR[..., None] * R[:, None, None, None, :]
    g1 = 2.0 * e(f1, 1) * R
    g2 = 2.0 * e(f1, 2) * I + 4.0 * e(f2, 2) * RR
    dR = (I[None, :, :, None] * R[:, None, None, :] + I[None, :, None, :] * R[:, None, :, None]
          + I[None, None, :, :] * R[:, :, None, None])
    g3 = 4.0 * e(f2, 3) * dR + 8.0 * e(f3, 3) * RRR
    dd = (I[:, :, None, None] * I[None, None, :, :] + I[:, None, :, None] * I[None, :, None, :]
          + I[:, None, None, :] * I[None, :, :, None])
    Ib = lambda a, b: I.reshape(tuple(3 if k in (a, b) else 1 for k in range(4)))  # noqa: E731
    Rb = lambda a: R.reshape((R.shape[0],) + tuple(3 if k == a else 1 for k in range(4)))  # noqa: E731
    dRR = (Ib(0, 1) * Rb(2) * Rb(3) + Ib(0, 2) * Rb(1) * Rb(3) + Ib(0, 3) * Rb(1) * Rb(2)
           + Ib(1, 2) * Rb(0) * Rb(3) + Ib(1, 3) * Rb(0) * Rb(2) + Ib(2, 3) * Rb(0) * Rb(1))
    g4 = 4.0 * e(f2, 4) * dd + 8.0 * e(f3, 4) * dRR + 16.0 * e(f4, 4) * RRRR
    return f0, g1, g2, g3, g4


# --------------------------------------------------------------------------- field evaluation
def fmm_field(Y: mx.array, q: mx.array, forest: Forest, eps: float = EPS, with_grad: bool = True):
    """Potentials phi (B, N, H) and gradients grad phi (B, N, H, 3) of the softened kernel.

    Y: (B, N, 3) coordinates matching the forest (differentiable). q: (B, N, H) charges.
    Self-interaction j = i is excluded.
    """
    B, N, H = q.shape
    f = forest
    nl = 2 ** f.L
    ls = f.ls
    sl = f.slots.reshape(-1)
    mask_np = (sl >= 0).astype(np.float32)
    idx = mx.array(np.where(sl >= 0, sl, 0).astype(np.int32))
    m = mx.array(mask_np).reshape(B * nl, ls, 1)
    P = mx.take(Y.reshape(B * N, 3), idx, axis=0).reshape(B * nl, ls, 3)
    Qs = mx.take(q.reshape(B * N, H), idx, axis=0).reshape(B * nl, ls, H) * m
    phi = mx.zeros((B * nl * ls, H))
    grad = mx.zeros((B * nl * ls, H, 3)) if with_grad else None

    # ---- far field: per level moments, M2L, L2P
    for l in range(f.L + 1):
        t_np, s_np = f.far[l]
        if len(t_np) == 0:
            continue
        nc = B * 2 ** l
        s = ls * 2 ** (f.L - l)
        Pl = P.reshape(nc, s, 3)
        ml = m.reshape(nc, s, 1)
        ql = Qs.reshape(nc, s, H)
        c = (Pl * ml).sum(1) / ml.sum(1)
        rel = (Pl - c[:, None, :]) * ml
        Q0 = ql.sum(1)                                            # (nc, H)
        D1 = mx.einsum("csh,csi->chi", ql, rel)                   # (nc, H, 3)
        S2 = mx.einsum("csh,csi,csj->chij", ql, rel, rel)         # (nc, H, 3, 3)
        t = mx.array(t_np.astype(np.int32))
        sidx = mx.array(s_np.astype(np.int32))
        R = mx.take(c, t, axis=0) - mx.take(c, sidx, axis=0)
        g0, g1, g2, g3, g4 = derivative_tensors(R, eps)
        Qp, Dp, Sp = mx.take(Q0, sidx, axis=0), mx.take(D1, sidx, axis=0), mx.take(S2, sidx, axis=0)
        L0 = Qp * g0[:, None] - mx.einsum("phi,pi->ph", Dp, g1) + 0.5 * mx.einsum("phij,pij->ph", Sp, g2)
        L1 = (Qp[..., None] * g1[:, None, :] - mx.einsum("phi,pik->phk", Dp, g2)
              + 0.5 * mx.einsum("phij,pijk->phk", Sp, g3))
        L2 = 0.5 * (Qp[..., None, None] * g2[:, None] - mx.einsum("phi,pikl->phkl", Dp, g3)
                    + 0.5 * mx.einsum("phij,pijkl->phkl", Sp, g4))
        Lc0 = mx.zeros((nc, H)).at[t].add(L0)
        Lc1 = mx.zeros((nc, H, 3)).at[t].add(L1)
        Lc2 = mx.zeros((nc, H, 3, 3)).at[t].add(L2)
        tt = Pl - c[:, None, :]                                    # (nc, s, 3)
        val = (Lc0[:, None] + mx.einsum("chk,csk->csh", Lc1, tt)
               + mx.einsum("csk,chkl,csl->csh", tt, Lc2, tt))
        phi = phi + val.reshape(-1, H)
        if with_grad:
            gv = Lc1[:, None] + 2.0 * mx.einsum("chkl,csl->cshk", Lc2, tt)
            grad = grad + gv.reshape(-1, H, 3)

    # ---- near field: direct leaf-leaf interactions
    tn, sn = f.near
    if len(tn):
        t = mx.array(tn.astype(np.int32))
        sidx = mx.array(sn.astype(np.int32))
        ctr = mx.take(c_leaf := (P * m).sum(1) / m.sum(1), t, axis=0)[:, None, :]
        Pt = mx.take(P, t, axis=0) - ctr
        Ps = mx.take(P, sidx, axis=0) - ctr
        qs = mx.take(Qs, sidx, axis=0)
        rho = ((Pt * Pt).sum(-1)[:, :, None] + (Ps * Ps).sum(-1)[:, None, :]
               - 2.0 * (Pt @ Ps.transpose(0, 2, 1)) + eps * eps)
        rho = mx.maximum(rho, eps * eps)
        same = mx.array((tn == sn).astype(np.float32))[:, None, None] * mx.eye(ls)[None]
        W = mx.rsqrt(rho) * (1.0 - same)
        phi = phi + mx.zeros((B * nl, ls, H)).at[t].add(W @ qs).reshape(-1, H)
        if with_grad:
            W3 = W / rho
            a = W3 @ qs                                            # (np, ls, H)
            bq = (W3 @ (qs[..., None] * Ps[:, :, None, :]).reshape(len(tn), ls, H * 3)).reshape(len(tn), ls, H, 3)
            gn = -(Pt[:, :, None, :] * a[..., None] - bq)
            grad = grad + mx.zeros((B * nl, ls, H, 3)).at[t].add(gn).reshape(-1, H, 3)
        del c_leaf

    inv = mx.array(f.inv.astype(np.int32))
    phi_out = mx.take(phi, inv, axis=0).reshape(B, N, H)
    grad_out = mx.take(grad, inv, axis=0).reshape(B, N, H, 3) if with_grad else None
    return phi_out, grad_out


def direct_field(Y: mx.array, q: mx.array, eps: float = EPS, chunk: int = 1024, with_grad: bool = True):
    """Exact O(N^2) reference for fmm_field (self term excluded)."""
    B, N, H = q.shape
    phis, grads = [], []
    for i0 in range(0, N, chunk):
        i1 = min(N, i0 + chunk)
        d = Y[:, i0:i1, None, :] - Y[:, None, :, :]                # (B, c, N, 3)
        rho = (d * d).sum(-1) + eps * eps
        self_m = (mx.arange(i0, i1)[:, None] == mx.arange(N)[None]).astype(mx.float32)
        W = mx.rsqrt(rho) * (1.0 - self_m)
        phis.append(W @ q)
        if with_grad:
            W3 = W / rho
            grads.append(-(mx.einsum("bcn,bnh,bcnk->bchk", W3, q, d)))
        mx.eval(phis[-1], *(grads[-1:] if with_grad else []))
    phi = mx.concatenate(phis, axis=1)
    return phi, (mx.concatenate(grads, axis=1) if with_grad else None)


# --------------------------------------------------------------------------- k-NN from Morton order
def morton_knn(X: np.ndarray, Ys: np.ndarray, orders: np.ndarray, k: int, window: int = 16,
               exclude: int = 0) -> np.ndarray:
    """Approximate k nearest neighbours of every point from a +-window scan of its Morton order.

    X: (B, N, D) coordinates used for the distances; Ys only fixes the order (given by `orders`).
    Pairs with |i - j| <= exclude (chain neighbours) are skipped. Returns (B, N, k) indices.
    """
    B, N, _ = X.shape
    w = min(window, max(1, (N - 1) // 2))
    out = np.empty((B, N, k), np.int64)
    offs = np.concatenate([np.arange(-w, 0), np.arange(1, w + 1)])
    for b in range(B):
        o = orders[b]
        pos = np.arange(N)[:, None] + offs[None]
        pos = np.clip(pos, 0, N - 1)
        cand_sorted = o[pos]                                      # (N, 2w) candidates of o[p]
        cand = np.empty_like(cand_sorted)
        cand[o] = cand_sorted
        ii = np.arange(N)[:, None]
        d = ((X[b][cand] - X[b][:, None, :]) ** 2).sum(-1)
        bad = np.abs(cand - ii) <= exclude
        d = np.where(bad, np.inf, d)
        kk = min(k, cand.shape[1])
        sel = np.argpartition(d, kk - 1, axis=1)[:, :kk]
        nb = np.take_along_axis(cand, sel, 1)
        dd = np.take_along_axis(d, sel, 1)
        nb = np.where(np.isinf(dd), ii, nb)                       # fallback: self loop (masked later)
        if kk < k:
            nb = np.concatenate([nb, np.repeat(ii, k - kk, 1)], 1)
        out[b] = nb
    return out
