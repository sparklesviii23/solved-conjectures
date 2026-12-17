"""Persistent compressed pair state for a stack of triangle multiplicative blocks (Apple MLX).

State of one pair tensor z in leaf order, N_pad = M b:

    near : [E, b, b, C]       dense blocks z[u, v] for the near pairs (u, v) (diagonal included)
    core : [M * M, C, r, r]   far blocks z[u, v] = Q_u core[u, v] Q_v^T (zero at near pairs)
    Q    : [M, b, r]          one orthonormal basis per cluster, shared by rows, columns, all channels
                              and all layers; zero on padding rows

Memory O(E b^2 C + M^2 r^2 C) instead of O(N^2 C).

Every block computes the *unmodified* gated update

    z_n = LN(z);  a = sig(W_ag z_n) * (W_ap z_n);  b = sig(W_bg z_n) * (W_bp z_n)
    y   = a b^T (outgoing) or a^T b (incoming)
    z  <- z + sig(W_g z_n) * W_z LN_out(y)

Near blocks are processed exactly. Far blocks are rebuilt in fixed-size chunks (a few hundred b x b
blocks), the exact entrywise operations are applied, and the result is projected back onto
Q_u (.) Q_v^T. The contraction itself never leaves the compressed form. With r = b (Q_u spanning
every real row) all projections are identities and the result equals the dense block; for r < b the
only error is the projection of a, b, y and the update onto the fixed cluster bases.

No N x N array is allocated at any point; the largest temporaries are one chunk of far blocks and
the (M r) x (M r) core product.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

try:
    import mlx.core as mx
except ImportError:  # pragma: no cover
    mx = None


# ----------------------------------------------------------------------------- structure
def _bucket(keys: np.ndarray, lists: list):
    """Power-of-two padded buckets: [(keys[n, *], idx[n, D], mask[n, D])]."""
    lens = np.array([len(x) for x in lists], dtype=np.int64)
    width = 1 << np.ceil(np.log2(np.maximum(lens, 1))).astype(int)
    out = []
    for w in np.unique(width):
        sel = np.flatnonzero((width == w) & (lens > 0))
        if len(sel) == 0:
            continue
        idx = np.zeros((len(sel), w), dtype=np.int64)
        msk = np.zeros((len(sel), w), dtype=np.float32)
        for row, i in enumerate(sel):  # setup only
            idx[row, : lens[i]] = lists[i]
            idx[row, lens[i]:] = lists[i][0]
            msk[row, : lens[i]] = 1
        out.append((keys[sel], idx, msk))
    return out


class Structure:
    """Static block structure derived from a symmetric far mask (setup cost O(M^2 d))."""

    def __init__(self, far: np.ndarray, b: int, real: np.ndarray):
        far = np.asarray(far, bool)
        far = far & far.T
        np.fill_diagonal(far, False)
        M = far.shape[0]
        self.m, self.b = M, b
        near = ~far
        self.far_np = far
        self.near_pairs = np.argwhere(near).astype(np.int64)  # sorted (u, v)
        self.far_pairs = np.argwhere(far).astype(np.int64)
        E = len(self.near_pairs)
        nid = np.full((M, M), -1, dtype=np.int64)
        nid[self.near_pairs[:, 0], self.near_pairs[:, 1]] = np.arange(E)
        self.near_id = nid
        self.transpose_perm = nid[self.near_pairs[:, 1], self.near_pairs[:, 0]]
        rows = [np.flatnonzero(near[u]) for u in range(M)]
        # near outputs p = (u, v): T1 over k in N(u) & N(v); T2 over k in N(u); T3 over k in N(v)
        t1 = [np.flatnonzero(near[u] & near[v]) for u, v in self.near_pairs]
        self.t1_buckets = _bucket(np.arange(E), t1)
        self.t2_buckets = _bucket(np.arange(E), [rows[u] for u, _ in self.near_pairs])
        self.t3_buckets = _bucket(np.arange(E), [rows[v] for _, v in self.near_pairs])
        # far outputs with a common near k (projection correction of term 1)
        common = near.astype(np.int64) @ near.astype(np.int64).T
        fc = self.far_pairs[common[self.far_pairs[:, 0], self.far_pairs[:, 1]] > 0]
        self.corr_pairs = fc
        self.corr_buckets = _bucket(np.arange(len(fc)),
                                    [np.flatnonzero(near[u] & near[v]) for u, v in fc]) if len(fc) else []
        self.real = real.astype(np.float32)  # [M, b]
        self.far_flat = (self.far_pairs[:, 0] * M + self.far_pairs[:, 1]).astype(np.int64)
        self.near_flat = (self.near_pairs[:, 0] * M + self.near_pairs[:, 1]).astype(np.int64)

    @property
    def n_near(self) -> int:
        return len(self.near_pairs)


@dataclass
class H2State:
    near: "mx.array"  # [E, b, b, C]
    core: "mx.array"  # [M*M, C, r, r]

    def nbytes(self) -> int:
        return self.near.nbytes + self.core.nbytes


# ----------------------------------------------------------------------------- parameters
@dataclass
class BlockParams:
    direction: str
    ln_in_w: "mx.array"
    ln_in_b: "mx.array"
    w_ab: "mx.array"  # [C, 4 C_h]  columns: a_p | a_g | b_p | b_g
    w_g: "mx.array"  # [C, C]
    w_z: "mx.array"  # [C_h, C]
    ln_out_w: "mx.array"
    ln_out_b: "mx.array"

    @staticmethod
    def from_torch(blk, dtype=None) -> "BlockParams":
        def t(x):
            a = mx.array(x.detach().cpu().float().numpy())
            return a.astype(dtype) if dtype is not None else a

        w_ab = np.concatenate([blk.a_p.weight.detach().numpy().T, blk.a_g.weight.detach().numpy().T,
                               blk.b_p.weight.detach().numpy().T, blk.b_g.weight.detach().numpy().T], 1)
        return BlockParams(blk.direction, t(blk.ln_in.weight), t(blk.ln_in.bias),
                           mx.array(w_ab).astype(dtype or mx.float32), t(blk.g.weight).T, t(blk.z.weight).T,
                           t(blk.ln_out.weight), t(blk.ln_out.bias))


def _pair_contract(X, Y):
    """sum over (d, t) of X[n, d, c, i, t] Y[n, d, c, j, t] -> [n, c, i, j] as one batched GEMM
    (mx.einsum would broadcast an [n, d, c, i, j, t] intermediate)."""
    n, d, c, i, t = X.shape
    j = Y.shape[3]
    Xr = X.transpose(0, 2, 3, 1, 4).reshape(n, c, i, d * t)
    Yr = Y.transpose(0, 2, 3, 1, 4).reshape(n, c, j, d * t)
    return Xr @ Yr.swapaxes(-1, -2)


def _ln(x, w, b):
    return mx.fast.layer_norm(x, w, b, 1e-5)


def _ab_core(Z, w, bias, w_ab):
    """Entrywise stage-A map on channel-last blocks (compiled with mx.compile)."""
    zn = _ln(Z, w, bias)
    h = zn @ w_ab
    ch = w_ab.shape[1] // 4
    return mx.sigmoid(h[..., ch:2 * ch]) * h[..., :ch], mx.sigmoid(h[..., 3 * ch:]) * h[..., 2 * ch:3 * ch]


def _upd_core(Z, Y, w, bias, w_g, wo, bo, w_z):
    """Entrywise stage-C map: sig(W_g LN(z)) * W_z LN_out(y) (compiled with mx.compile)."""
    return mx.sigmoid(_ln(Z, w, bias) @ w_g) * (_ln(Y, wo, bo) @ w_z)


# ----------------------------------------------------------------------------- bases
def bases_from_sketch(sk: np.ndarray, real: np.ndarray, r: int) -> np.ndarray:
    """sk: [C, M, b, k] far-field range sketches. Returns Q [C, M, b, r]: per channel and cluster the
    top-r left singular directions of the sketch, completed inside the real rows (so r >= #real gives a
    basis of every real row), zero on padding rows and with orthonormal or zero columns."""
    C, M, b, k = sk.shape
    Q = np.zeros((C, M, b, r), dtype=np.float32)
    for u in range(M):  # setup-size loop over clusters; channels are batched
        ridx = np.flatnonzero(real[u] > 0)
        X = sk[:, u][:, ridx].astype(np.float64)  # [C, n_u, k]
        scale = np.linalg.norm(X, axis=(1, 2), keepdims=True) + 1e-30
        eye = np.broadcast_to(1e-6 * np.eye(len(ridx)), (C, len(ridx), len(ridx)))
        U, _, _ = np.linalg.svd(np.concatenate([X / scale, eye], 2), full_matrices=False)
        rr = min(r, len(ridx))
        Q[:, u, ridx, :rr] = U[..., :rr]
    return Q


# ----------------------------------------------------------------------------- engine
class PersistentH2:
    """Compressed-state execution of a ``TriangleStack`` (weights copied from PyTorch).

    Bases are per channel and per cluster. ``Qz`` [C, M, b, r] carries the state z; every block builds
    ``Qab`` [C_h, M, b, r] for a, b and y from a streaming sketch of a and b (pass 1) before projecting
    them (pass 2), and refreshes ``Qz`` from a sketch of z + dz the same way. Rows and columns share the
    basis of their cluster, which gives a and b a common middle basis for the contraction.
    """

    def __init__(self, layout, far: np.ndarray, rank: int, dtype=None, chunk_mb: float = 128.0,
                 oversample: int = 8, seed: int = 0, use_metal: bool = True, metal_core: bool = False,
                 z_refresh: int = 1, core_dtype=None):
        if mx is None:
            raise RuntimeError("mlx is not installed")
        self.dtype = dtype or mx.float32
        # Far cores carry whole-block norms (|core| ~ b max|entry|, ~1e5 for y at N = 1024), which
        # overflow fp16; they are small, so they are kept in fp32 whatever the entry dtype.
        self.core_dtype = core_dtype or mx.float32
        self.b, self.m = layout.b, layout.m
        self.r = min(rank, self.b)
        self.s = min(self.r + oversample, self.b)
        real = (layout.perm < layout.n).reshape(self.m, self.b)
        self.st = Structure(far, self.b, real)
        self.real_np = real.astype(np.float32)
        self.chunk_mb = chunk_mb
        self.use_metal = use_metal  # Metal kernel for the near x near term (faster and gather-free)
        self.metal_core = metal_core  # Metal r x r core kernel (slower than the MLX GEMM; off by default)
        self.Qz = None
        self.z_refresh = max(1, z_refresh)  # re-sketch the z basis every z_refresh blocks (1 = every block)
        self.blocks_done = 0
        self._ab_c = mx.compile(_ab_core)
        self._upd_c = mx.compile(_upd_core)
        st = self.st
        rng = np.random.default_rng(seed)
        self.omega = mx.array(rng.standard_normal((self.m, self.b, self.s)).astype(np.float32) / np.sqrt(self.s))
        self.psi = mx.array(rng.standard_normal((self.m, self.b, self.s)).astype(np.float32) / np.sqrt(self.s))
        self.omega2 = mx.array(rng.standard_normal((self.m, self.b, self.s)).astype(np.float32) / np.sqrt(self.s))
        self.psi2 = mx.array(rng.standard_normal((self.m, self.b, self.s)).astype(np.float32) / np.sqrt(self.s))
        self._bases_compiled = mx.compile(self._bases_impl)
        self.near_u = mx.array(st.near_pairs[:, 0].astype(np.int32))
        self.near_v = mx.array(st.near_pairs[:, 1].astype(np.int32))
        self.far_u = mx.array(st.far_pairs[:, 0].astype(np.int32))
        self.far_v = mx.array(st.far_pairs[:, 1].astype(np.int32))
        self.far_flat = mx.array(st.far_flat.astype(np.int32))
        self.near_flat = mx.array(st.near_flat.astype(np.int32))
        self.tperm = mx.array(st.transpose_perm.astype(np.int32))
        rl = self.real_np
        self.near_mask = mx.array(rl[st.near_pairs[:, 0]][:, :, None] * rl[st.near_pairs[:, 1]][:, None, :])[..., None]
        far_m = np.zeros((self.m * self.m,), np.float32)
        far_m[st.far_flat] = 1
        self.far_flat_mask = mx.array(far_m)
        self.n_far = len(st.far_pairs)

    # ------------------------------------------------------------------ helpers
    def _chunks(self, C: int):
        per = self.b * self.b * max(C, 1) * 4 * 8
        step = max(1, int(self.chunk_mb * 2 ** 20 // per))
        for i in range(0, self.n_far, step):
            yield slice(i, min(self.n_far, i + step))

    @staticmethod
    def _qpair(Q, sl_u, sl_v):
        """Per-channel bases of a chunk of pairs: Q [C, M, b, r] -> [F, C, b, r] twice."""
        return Q[:, sl_u].transpose(1, 0, 2, 3), Q[:, sl_v].transpose(1, 0, 2, 3)

    def _reconstruct(self, core, qu, qv):
        """core [F, C, r, r], qu, qv [F, C, b, r] -> channel-last blocks [F, b, b, C] (entry dtype)."""
        return ((qu @ core.astype(self.dtype)) @ qv.swapaxes(-1, -2)).transpose(0, 2, 3, 1)

    def _project(self, X, qu, qv):
        """channel-last [F, b, b, C] -> [F, C, r, r] (core dtype)."""
        cd = self.core_dtype
        return (qu.astype(cd).swapaxes(-1, -2) @ X.transpose(0, 3, 1, 2).astype(cd)) @ qv.astype(cd)

    def _sketch_add(self, X, u, v, acc, second: bool = False):
        """Accumulate range sketches of channel-last far blocks X [F, b, b, C] into acc [C, M, b, 2s]:
        cluster u collects X[u, v] Omega_v in [..., :s], cluster v collects X[u, v]^T Psi_u in [..., s:]."""
        Xc = X.transpose(0, 3, 1, 2)  # [F, C, b, b]
        om, ps = (self.omega2, self.psi2) if second else (self.omega, self.psi)
        rows = Xc @ om[v][:, None]  # [F, C, b, s]
        cols = Xc.swapaxes(-1, -2) @ ps[u][:, None]
        s = self.s
        acc = acc.at[:, u, :, :s].add(rows.transpose(1, 0, 2, 3))
        acc = acc.at[:, v, :, s:].add(cols.transpose(1, 0, 2, 3))
        return acc

    def _new_acc(self, C):
        return mx.zeros((C, self.m, self.b, 2 * self.s))

    @staticmethod
    def _cgs2(Y, keep_tol=1e-6):
        """Orthonormalize the columns of Y [..., n, k] (two Gram-Schmidt passes; dependent columns -> 0)."""
        cols = []
        for j in range(Y.shape[-1]):  # k <= b, each step one batched op
            v = Y[..., j:j + 1]
            for _ in range(2):
                if cols:
                    Qc = mx.concatenate(cols, -1)
                    v = v - Qc @ (Qc.swapaxes(-1, -2) @ v)
            nrm = mx.sqrt(mx.sum(v * v, axis=-2, keepdims=True))
            cols.append(mx.where(nrm > keep_tol, v / mx.maximum(nrm, 1e-30), 0.0))
        return mx.concatenate(cols, -1)

    def _bases(self, acc_list):
        Y = acc_list[0]
        for extra in acc_list[1:]:  # independent sketch operators: a valid sketch of the concatenation
            Y = Y + extra
        return self._bases_compiled(Y.astype(mx.float32))

    @staticmethod
    def _polar(V, iters: int = 30):
        """Orthonormal polar factor of V [..., n, k] by Newton-Schulz (batched GEMMs only). Zero rows stay
        zero; exactly dependent directions stay zero (a partial isometry, still a valid projector)."""
        X = V / (mx.sqrt(mx.sum(V * V, axis=(-2, -1), keepdims=True)) + 1e-30)
        for _ in range(iters):
            X = 1.5 * X - 0.5 * X @ (X.swapaxes(-1, -2) @ X)
        return X

    def _bases_impl(self, Y, iters: int = 8):
        """Per-channel bases on the GPU from sketches Y [C, M, b, k]: CGS2 to an orthonormal basis Q_k of
        the sketch range (dependent columns dropped), then the dominant r directions of the sketch by
        subspace iteration on the k x k Gram B B^T, B = Q_k^T Y. For r >= b the identity on the real
        rows is returned (no compression, exact)."""
        real = mx.array(self.real_np)[None, :, :, None]
        if self.r >= self.b:
            eye = mx.broadcast_to(mx.eye(self.b), Y.shape[:2] + (self.b, self.b)) * real
            return eye.astype(self.dtype)
        Y = Y * real
        Y = Y / (mx.sqrt(mx.sum(Y * Y, axis=(-2, -1), keepdims=True)) + 1e-30)
        Qk = self._cgs2(Y, keep_tol=1e-7)
        k = Qk.shape[-1]
        if self.r >= k:
            return Qk.astype(self.dtype)
        Bm = Qk.swapaxes(-1, -2) @ Y
        G = Bm @ Bm.swapaxes(-1, -2)
        V = mx.broadcast_to(mx.eye(k)[:, : self.r], G.shape[:-2] + (k, self.r))
        for _ in range(iters):
            V = self._cgs2(G @ V, keep_tol=0.0)
        return (Qk @ V).astype(self.dtype)

    def _scatter_far(self, parts, C):
        core = mx.zeros((self.m * self.m, C, self.r, self.r), dtype=self.core_dtype)
        if parts:
            core = core.at[self.far_flat].add(mx.concatenate(parts, 0).astype(self.core_dtype))
        return core

    # ------------------------------------------------------------------ compression
    def compress(self, row_block, C: int) -> H2State:
        """Two streaming passes over block rows; ``row_block(u)`` returns z[u-rows] as [b, N_pad, C]
        in leaf order. Pass 1 sketches the far rows and columns, pass 2 keeps near blocks and projects
        far blocks on the new per-channel bases. Peak memory: one block row plus the compressed state."""
        M, b, st = self.m, self.b, self.st
        farm = mx.array(st.far_np.astype(np.float32))
        acc = self._new_acc(C)
        for u in range(M):
            zr = mx.array(row_block(u)).astype(mx.float32).reshape(b, M, b, C).transpose(1, 0, 2, 3)
            fv = np.flatnonzero(st.far_np[u])
            if len(fv):
                fvi = mx.array(fv.astype(np.int32))
                acc = self._sketch_add(zr[fvi], mx.full((len(fv),), u, dtype=mx.int32), fvi, acc)
                mx.eval(acc)
        self.Qz = self._bases([acc])
        near_rows, cores = [], []
        for u in range(M):
            zr = mx.array(row_block(u)).astype(self.dtype).reshape(b, M, b, C).transpose(1, 0, 2, 3)
            near_rows.append(zr[mx.array(np.flatnonzero(~st.far_np[u]).astype(np.int32))])
            fv = np.flatnonzero(st.far_np[u])
            if len(fv):
                fvi = mx.array(fv.astype(np.int32))
                qu, qv = self._qpair(self.Qz, mx.full((len(fv),), u, dtype=mx.int32), fvi)
                cores.append(self._project(zr[fvi], qu, qv))
                mx.eval(cores[-1])
            mx.eval(near_rows[-1])
        state = H2State(mx.concatenate(near_rows, 0), self._scatter_far(cores, C))
        mx.eval(state.near, state.core)
        return state

    def compress_dense(self, z_leaf) -> H2State:
        b = self.b
        return self.compress(lambda u: z_leaf[u * b:(u + 1) * b], z_leaf.shape[-1])

    def decompress(self, state: H2State) -> "mx.array":
        M, b = self.m, self.b
        C = state.near.shape[-1]
        blocks = mx.zeros((M * M, b, b, C), dtype=state.near.dtype)
        blocks = blocks.at[self.near_flat].add(state.near)
        for sl in self._chunks(C):
            qu, qv = self._qpair(self.Qz, self.far_u[sl], self.far_v[sl])
            blocks = blocks.at[self.far_flat[sl]].add(self._reconstruct(state.core[self.far_flat[sl]], qu, qv))
            mx.eval(blocks)
        return blocks.reshape(M, M, b, b, C).transpose(0, 2, 1, 3, 4).reshape(M * b, M * b, C)

    # ------------------------------------------------------------------ stage A
    def _ab_entries(self, Z, p: BlockParams, mask=None):
        a, bb = self._ab_c(Z, p.ln_in_w, p.ln_in_b, p.w_ab)
        if mask is not None:
            a, bb = a * mask, bb * mask
        return a, bb

    def stage_a(self, z: H2State, p: BlockParams):
        a_near, b_near = self._ab_entries(z.near, p, self.near_mask)
        Ch = p.w_ab.shape[1] // 4
        C = z.near.shape[-1]
        M, b = self.m, self.b
        acc_a = self._new_acc(Ch)
        acc_b = self._new_acc(Ch)
        for sl in self._chunks(max(C, 2 * Ch)):  # pass 1: sketch a and b
            u, v = self.far_u[sl], self.far_v[sl]
            qu, qv = self._qpair(self.Qz, u, v)
            a, bb = self._ab_entries(self._reconstruct(z.core[self.far_flat[sl]], qu, qv), p)
            acc_a = self._sketch_add(a.astype(mx.float32), u, v, acc_a)
            acc_b = self._sketch_add(bb.astype(mx.float32), u, v, acc_b, second=True)
            mx.eval(acc_a, acc_b)
        Qab = self._bases([acc_a, acc_b])
        ca, cb = [], []
        for sl in self._chunks(max(C, 2 * Ch)):  # pass 2: project
            u, v = self.far_u[sl], self.far_v[sl]
            qu, qv = self._qpair(self.Qz, u, v)
            a, bb = self._ab_entries(self._reconstruct(z.core[self.far_flat[sl]], qu, qv), p)
            wu, wv = self._qpair(Qab, u, v)
            ca.append(self._project(a, wu, wv))
            cb.append(self._project(bb, wu, wv))
            mx.eval(ca[-1], cb[-1])
        return H2State(a_near, self._scatter_far(ca, Ch)), H2State(b_near, self._scatter_far(cb, Ch)), Qab

    # ------------------------------------------------------------------ stage B
    def transpose_state(self, s: H2State) -> H2State:
        M = self.m
        near = s.near[self.tperm].swapaxes(1, 2)
        C, r = s.core.shape[1], s.core.shape[2]
        core = s.core.reshape(M, M, C, r, r).transpose(1, 0, 2, 4, 3).reshape(M * M, C, r, r)
        return H2State(near, core)

    def _tick(self, name):
        """Accumulate wall time of contraction terms when self.prof is a dict (profiling only)."""
        if getattr(self, "prof", None) is None:
            return
        import time as _t
        mx.synchronize()
        now = _t.perf_counter()
        if getattr(self, "_t_last", None) is not None:
            self.prof[name] = self.prof.get(name, 0.0) + (now - self._t_last) * 1e3
        self._t_last = now

    def contract(self, a: H2State, b: H2State, Q) -> H2State:
        """Outgoing y = a b^T in compressed form (per-channel bases Q [C, M, b, r] shared by rows and
        columns of a, b and y); near outputs exact, far outputs projected on Q (x) Q."""
        st, M, r = self.st, self.m, self.r
        E = st.n_near
        C = a.near.shape[-1]
        prof = getattr(self, "prof", None) is not None
        if prof:
            self._t_last = None
            self._tick("start")
        An = a.near.transpose(0, 3, 1, 2)  # [E, C, b, b]
        Bn = b.near.transpose(0, 3, 1, 2)
        Q = Q.astype(self.core_dtype)
        An, Bn = An.astype(self.core_dtype), Bn.astype(self.core_dtype)
        Qu, Qk = self._qpair(Q, self.near_u, self.near_v)  # [E, C, b, r]
        PA, PB = An @ Qk, Bn @ Qk  # A_n[u,k] Q_k
        LA, LB = Qu.swapaxes(-1, -2) @ An, Qu.swapaxes(-1, -2) @ Bn  # Q_u^T A_n[u,k]
        RA, RB = LA @ Qk, LB @ Qk
        if prof:
            mx.eval(PA, PB, LA, LB, RA, RB)
            self._tick("near projections PA/LA/RA")
        PAc = a.core.at[self.near_flat].add(RA)
        PBc = b.core.at[self.near_flat].add(RB)
        if self.metal_core:
            from .metal_kernels import core_contract
            Yc = core_contract(PAc, PBc, M)
        else:
            def gl(c):
                return c.reshape(M, M, C, r, r).transpose(2, 0, 3, 1, 4).reshape(C, M * r, M * r)
            Yc = gl(PAc) @ gl(PBc).swapaxes(-1, -2)
            Yc = Yc.reshape(C, M, r, M, r).transpose(1, 3, 0, 2, 4).reshape(M * M, C, r, r)
        if prof:
            mx.eval(Yc)
            self._tick("far core GEMM (M r)^3")
        if st.corr_buckets:  # far outputs sharing a near k: add LA (I - Q_k Q_k^T) LB^T
            corr, keys = [], []
            for kk_all, K_all, msk_all in st.corr_buckets:
                D = K_all.shape[1]
                step = max(1, int(64 * 2 ** 20 // (D * C * r * self.b * 4 * 3)))  # memory tiling
                for i in range(0, len(kk_all), step):
                    kk, K, msk = kk_all[i:i + step], K_all[i:i + step], msk_all[i:i + step]
                    uv = st.corr_pairs[kk]
                    ea = mx.array(st.near_id[uv[:, 0:1], K].astype(np.int32))
                    eb = mx.array(st.near_id[uv[:, 1:2], K].astype(np.int32))
                    mk = mx.array(msk)[:, :, None, None, None].astype(LA.dtype)
                    c_ = _pair_contract(LA[ea] * mk, LB[eb]) - _pair_contract(RA[ea] * mk, RB[eb])
                    mx.eval(c_)
                    corr.append(c_)
                    keys.append(uv[:, 0] * M + uv[:, 1])
            Yc = Yc.at[mx.array(np.concatenate(keys).astype(np.int32))].add(mx.concatenate(corr, 0))
        Yc = Yc * self.far_flat_mask[:, None, None, None].astype(Yc.dtype)
        mx.eval(Yc)  # evaluation boundaries keep the lazily built terms from being alive together
        self._tick("far correction (shared near k)")
        Sa = a.core.reshape(M, M, C, r, r)
        Sb = b.core.reshape(M, M, C, r, r)
        Yn = self._near_t1(a.near.transpose(0, 3, 1, 2), b.near.transpose(0, 3, 1, 2)).astype(self.core_dtype)
        mx.eval(Yn)
        self._tick("near T1 (Metal)")
        nu, nv = st.near_pairs[:, 0], st.near_pairs[:, 1]
        Qm = Q.transpose(1, 0, 2, 3)  # [M, C, b, r]
        for keys_, K, msk in st.t2_buckets:  # (sum_{k in N(u)} PA[u,k] Sb[v,k]^T) Q_v^T
            u, v = nu[keys_], nv[keys_]
            ea = mx.array(st.near_id[u[:, None], K].astype(np.int32))
            sbg = Sb[mx.array(v[:, None].astype(np.int32)), mx.array(K.astype(np.int32))]
            mk = mx.array(msk)[:, :, None, None, None].astype(self.dtype)
            t = _pair_contract(PA[ea] * mk, sbg)  # [n, C, b, r]
            Yn = Yn.at[mx.array(keys_.astype(np.int32))].add(t @ Qm[mx.array(v.astype(np.int32))].swapaxes(-1, -2))
            mx.eval(Yn)
        self._tick("near T2 (near x far)")
        for keys_, K, msk in st.t3_buckets:  # Q_u (sum_{k in N(v)} Sa[u,k] PB[v,k]^T)
            u, v = nu[keys_], nv[keys_]
            eb = mx.array(st.near_id[v[:, None], K].astype(np.int32))
            sag = Sa[mx.array(u[:, None].astype(np.int32)), mx.array(K.astype(np.int32))]
            mk = mx.array(msk)[:, :, None, None, None].astype(self.dtype)
            t = _pair_contract(sag * mk, PB[eb])  # [n, C, r, b]
            Yn = Yn.at[mx.array(keys_.astype(np.int32))].add(Qm[mx.array(u.astype(np.int32))] @ t)
            mx.eval(Yn)
        su = Sa[self.near_u].transpose(0, 2, 3, 1, 4).reshape(E, C, r, M * r)
        sv = Sb[self.near_v].transpose(0, 2, 3, 1, 4).reshape(E, C, r, M * r)
        self._tick("near T3 (far x near)")
        Yn = Yn + (Qu @ (su @ sv.swapaxes(-1, -2))) @ Qk.swapaxes(-1, -2)  # Q_u (sum_k Sa Sb^T) Q_v^T
        if prof:
            mx.eval(Yn)
            self._tick("near T4 (far x far)")
        return H2State(Yn.transpose(0, 2, 3, 1).astype(self.dtype), Yc.astype(self.core_dtype))

    def _near_t1(self, An, Bn):
        st = self.st
        E, C, b, _ = An.shape
        if self.use_metal:
            from .metal_kernels import sparse_near_trimul
            return sparse_near_trimul(An, Bn, st)
        Yn = mx.zeros((E, C, b, b), dtype=An.dtype)
        nu, nv = st.near_pairs[:, 0], st.near_pairs[:, 1]
        for keys_, K, msk in st.t1_buckets:
            u, v = nu[keys_], nv[keys_]
            ea = mx.array(st.near_id[u[:, None], K].astype(np.int32))
            eb = mx.array(st.near_id[v[:, None], K].astype(np.int32))
            n, D = K.shape
            mk = mx.array(msk)[:, :, None, None, None].astype(An.dtype)
            Ag = (An[ea] * mk).transpose(0, 2, 3, 1, 4).reshape(n, C, b, D * b)
            Bg = Bn[eb].transpose(0, 2, 3, 1, 4).reshape(n, C, b, D * b)
            Yn = Yn.at[mx.array(keys_.astype(np.int32))].add(Ag @ Bg.swapaxes(-1, -2))
        return Yn

    # ------------------------------------------------------------------ stage C
    def _update_entries(self, Z, Y, p: BlockParams):
        return self._upd_c(Z, Y, p.ln_in_w, p.ln_in_b, p.w_g, p.ln_out_w, p.ln_out_b, p.w_z)

    def stage_c(self, z: H2State, y: H2State, Qy, p: BlockParams) -> H2State:
        near = z.near + self._update_entries(z.near, y.near, p)
        C = z.near.shape[-1]
        Ch = y.near.shape[-1]
        M, b = self.m, self.b
        acc = self._new_acc(C)

        def new_entries(sl):
            u, v = self.far_u[sl], self.far_v[sl]
            qu, qv = self._qpair(self.Qz, u, v)
            Z = self._reconstruct(z.core[self.far_flat[sl]], qu, qv)
            yu, yv = self._qpair(Qy, u, v)
            Y = self._reconstruct(y.core[self.far_flat[sl]], yu, yv)
            return Z + self._update_entries(Z, Y, p)

        refresh = self.blocks_done % self.z_refresh == 0
        self.blocks_done += 1
        if refresh:
            for sl in self._chunks(max(C, Ch) * 2):  # pass 1: sketch z + dz
                acc = self._sketch_add(new_entries(sl).astype(mx.float32), self.far_u[sl], self.far_v[sl], acc)
                mx.eval(acc)
            Qnew = self._bases([acc])
        else:  # keep the current basis: a single pass
            Qnew = self.Qz
        parts = []
        for sl in self._chunks(max(C, Ch) * 2):  # pass 2: project
            wu, wv = self._qpair(Qnew, self.far_u[sl], self.far_v[sl])
            parts.append(self._project(new_entries(sl), wu, wv))
            mx.eval(parts[-1])
        self.Qz = Qnew
        out = H2State(near, self._scatter_far(parts, C))
        mx.eval(out.near, out.core)
        return out

    # ------------------------------------------------------------------ block / stack
    def block(self, z: H2State, p: BlockParams) -> H2State:
        a, b, Qab = self.stage_a(z, p)
        mx.eval(a.near, a.core, b.near, b.core, Qab)
        if p.direction == "incoming":
            a, b = self.transpose_state(a), self.transpose_state(b)
        y = self.contract(a, b, Qab)
        mx.eval(y.near, y.core)
        del a, b
        return self.stage_c(z, y, Qab, p)

    def run(self, z: H2State, params: list, collect=None) -> H2State:
        for l, p in enumerate(params):
            z = self.block(z, p)
            if collect is not None:
                collect(l, z)
        return z


# ----------------------------------------------------------------------------- dense MLX reference
def dense_block_mlx(z, p: BlockParams, mask=None, row_chunk: int | None = None, contract=None):
    """Memory-lean dense block on z [N, N, C] (MLX); the projections are applied in row chunks so the
    peak is z, a, b, y and one chunk of temporaries. ``contract(A, B)`` (outgoing, [C, N, N]) replaces
    the dense contraction, e.g. by the v1 flat H^2 operator."""
    N = z.shape[0]
    rc = row_chunk or N
    Ch = p.w_ab.shape[1] // 4
    A_parts, B_parts = [], []
    for i in range(0, N, rc):
        zn = _ln(z[i:i + rc], p.ln_in_w, p.ln_in_b)
        h = zn @ p.w_ab
        a = mx.sigmoid(h[..., Ch:2 * Ch]) * h[..., :Ch]
        b = mx.sigmoid(h[..., 3 * Ch:]) * h[..., 2 * Ch:3 * Ch]
        if mask is not None:
            a, b = a * mask[i:i + rc, :, None], b * mask[i:i + rc, :, None]
        A_parts.append(a.transpose(2, 0, 1))
        B_parts.append(b.transpose(2, 0, 1))
        mx.eval(A_parts[-1], B_parts[-1])
    A = mx.concatenate(A_parts, 1)
    B = mx.concatenate(B_parts, 1)
    del A_parts, B_parts
    if contract is None:
        Y = A @ B.swapaxes(-1, -2) if p.direction == "outgoing" else A.swapaxes(-1, -2) @ B
    elif p.direction == "outgoing":
        Y = contract(A, B)
    else:
        Y = contract(A.swapaxes(-1, -2), B.swapaxes(-1, -2))
    mx.eval(Y)
    del A, B
    out = []
    for i in range(0, N, rc):
        zn = _ln(z[i:i + rc], p.ln_in_w, p.ln_in_b)
        g = mx.sigmoid(zn @ p.w_g)
        out.append(z[i:i + rc] + g * (_ln(Y[:, i:i + rc].transpose(1, 2, 0), p.ln_out_w, p.ln_out_b) @ p.w_z))
        mx.eval(out[-1])
    return mx.concatenate(out, 0)
