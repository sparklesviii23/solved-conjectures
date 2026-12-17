"""v4C: native Level-2 block on fixed piecewise-Legendre (Alpert scaling) bases.

Basis. On each leaf the b discrete points x_i = (2 i + 1) / b - 1 carry the orthonormal discrete
Legendre polynomials of degree 0..r-1 (monomials orthonormalized by float64 modified Gram-Schmidt,
twice): the scaling functions of Alpert's multiwavelet construction restricted to one leaf.
They are the same for every cluster, group and layer, so no basis is ever built during the forward
pass (no fibers, no host synchronization).

Skeleton. The r collocation rows are the discrete points nearest to the r Gauss-Legendre nodes; with
E = Phi[I] (r x r, invertible) the lifting is P = E^{-1} (exact polynomial interpolation).

Model. Near blocks get the exact gated update; far blocks are represented in the fixed bases and every
entrywise map is evaluated on the r x r collocation skeleton and interpolated back. The contraction
is the compressed one of v2-v4. At r = b the basis is complete and the block equals the dense block;
for r < b it is a different (fixed-basis) architecture, meant to be trained as such. ``native_dense_forward``
evaluates the same function through dense reconstruction (small N) so it can be differentiated.
"""
from __future__ import annotations

import numpy as np

try:
    import mlx.core as mx
except ImportError:  # pragma: no cover
    mx = None

from .v4_engine import V4Engine


def legendre_basis(b: int, r: int) -> np.ndarray:
    """[b, r] orthonormal discrete Legendre polynomials (float64, two Gram-Schmidt passes)."""
    x = (2 * np.arange(b) + 1) / b - 1.0
    V = np.vander(x, r, increasing=True)
    Q = np.zeros((b, r))
    for k in range(r):
        v = V[:, k].copy()
        for _ in range(2):
            v -= Q[:, :k] @ (Q[:, :k].T @ v)
        Q[:, k] = v / np.linalg.norm(v)
    return Q


def gauss_rows(b: int, r: int) -> np.ndarray:
    """Distinct discrete rows nearest to the r Gauss-Legendre nodes (sorted)."""
    if r >= b:
        return np.arange(b)
    nodes, _ = np.polynomial.legendre.leggauss(r)
    idx = np.clip(np.round((nodes + 1) * b / 2 - 0.5).astype(int), 0, b - 1)
    used = set()
    out = []
    for i in idx:  # resolve collisions to the nearest free row
        k = 0
        while True:
            for c in (i + k, i - k):
                if 0 <= c < b and c not in used:
                    used.add(c)
                    out.append(c)
                    break
            else:
                k += 1
                continue
            break
    return np.sort(np.array(out))


class AlpertNative(V4Engine):
    """Fixed-basis native block (inference path, reuses the v4 contraction and Metal kernels)."""

    def __init__(self, *args, **kw):
        kw.setdefault("s_blocks", 0)
        super().__init__(*args, **kw)
        self.p = self.r
        Phi = legendre_basis(self.b, self.r) if self.r < self.b else np.eye(self.b)
        self.Phi = Phi
        real = self.real
        Q = np.zeros((self.G, self.m, self.b, self.r), np.float32)
        for u in range(self.m):
            if real[u].all():
                Q[:, u] = Phi
            else:  # padded leaf: basis on its real rows (orthonormalized)
                ridx = np.flatnonzero(real[u] > 0)
                q = legendre_basis(len(ridx), min(self.r, len(ridx)))
                Q[:, u, ridx, : q.shape[1]] = q
        self.Qfixed = Q

    def _fiber_bases(self, z, fiber_map, extra=None):  # no fibers: the basis is fixed
        return self.Qfixed

    def _skeleton(self, Q):
        rows = gauss_rows(self.b, self.r)
        piv = np.broadcast_to(rows, (self.m, len(rows))).copy()
        E = Q[:, :, rows, :]  # [G, M, r, r]
        P = np.linalg.pinv(E.astype(np.float64)).astype(np.float32)
        kappa = np.linalg.cond(E.astype(np.float64))
        return dict(Q=self._mx(Q), P32=mx.array(P), piv=piv, kappa=kappa, guard=0)

    def compress(self, row_block, C: int):
        """One streaming pass: far blocks projected on the fixed basis, near blocks kept."""
        from .grouped_h2 import lift
        from .persistent_h2 import H2State
        self._C = C
        M, b = self.m, self.b
        self.Qz = self.Qfixed
        self.sk_z = self._skeleton(self.Qfixed)
        Q32 = self._mx(self.Qfixed, mx.float32)
        near_rows, cores = [], []
        for u in range(M):
            zr = mx.array(row_block(u)).astype(mx.float32).reshape(b, M, b, C).transpose(1, 0, 2, 3)
            near_rows.append(zr[mx.array(np.flatnonzero(~self.far[u]).astype(np.int32))].astype(self.dtype))
            fv = np.flatnonzero(self.far[u])
            if len(fv):
                Pu = self._sel(Q32, np.full(len(fv), u)).swapaxes(-1, -2)
                Pv = self._sel(Q32, fv).swapaxes(-1, -2)
                cores.append(lift(zr[mx.array(fv.astype(np.int32))], Pu, Pv))
                mx.eval(cores[-1])
            mx.eval(near_rows[-1])
        core = mx.concatenate(cores, 0)
        st = H2State(self._pack_near(mx.concatenate(near_rows, 0)), core.astype(self.cdt))
        mx.eval(st.core)
        return st


# ----------------------------------------------------------------------------- differentiable reference
def native_dense_forward(z_near, z_core, params, ctx):
    """One native block through dense reconstruction (same function as AlpertNative; small N only).

    z_near [E, b, b, C], z_core [F, C, r, r]; params: dict of mx arrays of one TriangleMultiplication;
    ctx: dict with Phi [b, r], P [r, r] (collocation inverse), rows (r), near_pairs, far_pairs, M, b,
    mask [N, N], direction. Returns (near', core')."""
    M, b = ctx["M"], ctx["b"]
    Phi, P, rows = ctx["Phi"], ctx["P"], ctx["rows"]
    N = M * b
    C = z_near.shape[-1]
    nu, nv = ctx["near_pairs"][:, 0], ctx["near_pairs"][:, 1]
    fu, fv = ctx["far_pairs"][:, 0], ctx["far_pairs"][:, 1]
    Eg = Phi[rows]  # [r, r]

    def ln(x, w, bias):
        return mx.fast.layer_norm(x, w, bias, 1e-5)

    def skel(core):  # [F, C, r, r] -> skeleton values [F, r, r, C]
        return (Eg[None, None] @ core @ Eg.T[None, None]).transpose(0, 2, 3, 1)

    def unskel(X):  # [F, r, r, C] -> cores
        return P[None, None] @ X.transpose(0, 3, 1, 2) @ P.T[None, None]

    def dense(near, core):
        blocks = mx.zeros((M * M, b, b, near.shape[-1]))
        blocks = blocks.at[mx.array(nu * M + nv)].add(near)
        far = (Phi[None, None] @ core @ Phi.T[None, None]).transpose(0, 2, 3, 1)
        blocks = blocks.at[mx.array(fu * M + fv)].add(far)
        return blocks.reshape(M, M, b, b, -1).transpose(0, 2, 1, 3, 4).reshape(N, N, -1)

    def ab(X, mask=None):
        zn = ln(X, params["ln_in_w"], params["ln_in_b"])
        h = zn @ params["w_ab"]
        ch = params["w_ab"].shape[1] // 4
        a = mx.sigmoid(h[..., ch:2 * ch]) * h[..., :ch]
        bb = mx.sigmoid(h[..., 3 * ch:]) * h[..., 2 * ch:3 * ch]
        if mask is not None:
            a, bb = a * mask, bb * mask
        return a, bb

    near_mask = ctx["near_mask"]
    an, bn = ab(z_near, near_mask)
    sa, sb = ab(skel(z_core))
    A = dense(an, unskel(sa)).transpose(2, 0, 1)
    B = dense(bn, unskel(sb)).transpose(2, 0, 1)
    Y = A @ B.swapaxes(-1, -2) if ctx["direction"] == "outgoing" else A.swapaxes(-1, -2) @ B
    Yb = Y.transpose(1, 2, 0).reshape(M, b, M, b, -1).transpose(0, 2, 1, 3, 4).reshape(M * M, b, b, -1)
    y_near = Yb[mx.array(nu * M + nv)]
    y_core = Phi.T[None, None] @ Yb[mx.array(fu * M + fv)].transpose(0, 3, 1, 2) @ Phi[None, None]

    def upd(Z, Yv):
        g = mx.sigmoid(ln(Z, params["ln_in_w"], params["ln_in_b"]) @ params["w_g"])
        return g * (ln(Yv, params["ln_out_w"], params["ln_out_b"]) @ params["w_z"])

    near2 = z_near + upd(z_near, y_near)
    zs, ys = skel(z_core), skel(y_core)
    core2 = unskel(zs + upd(zs, ys))
    return near2, core2


def native_dense_decompress(near, core, ctx):
    M, b, Phi = ctx["M"], ctx["b"], ctx["Phi"]
    N = M * b
    nu, nv = ctx["near_pairs"][:, 0], ctx["near_pairs"][:, 1]
    fu, fv = ctx["far_pairs"][:, 0], ctx["far_pairs"][:, 1]
    blocks = mx.zeros((M * M, b, b, near.shape[-1]))
    blocks = blocks.at[mx.array(nu * M + nv)].add(near)
    blocks = blocks.at[mx.array(fu * M + fv)].add((Phi[None, None] @ core @ Phi.T[None, None]).transpose(0, 2, 3, 1))
    return blocks.reshape(M, M, b, b, -1).transpose(0, 2, 1, 3, 4).reshape(N, N, -1)
