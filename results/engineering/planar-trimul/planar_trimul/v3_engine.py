"""v3 persistent block: QDEIM skeleton maps + cross-fiber basis updates + channel-grouped bases
with a strict memory lifetime.

State: near blocks [E, b, b, C] (entry dtype, exact) and *compact* far cores [F, C, r, r] (fp32: a core
carries a whole block norm, which overflows fp16 for y), grouped bases Qz [G, M, b, r] and the pivot
skeleton of Qz. One block:

  bases  Q_ab from cross fibers of a and b (b x p entries per sampled far pair, both orientations).
  A + B  fused, one channel group at a time: a_g, b_g on the near blocks (exact) and on the far
         skeleton (z evaluated exactly at (I_ab, I_ab), exact entrywise map, lifted with P_ab), then
         the compressed contraction y_g = a_g b_g^T (incoming: transposed); a_g, b_g are dropped
         before the next group. Peak: z, y and one group's a, b.
  C      bases Q_z' from cross fibers of z + dz; near blocks updated exactly (chunked); far: z and y
         evaluated at the new skeleton, z + dz formed with the exact map, lifted with P_z'.

Exact at r = p = b (identity bases, all real rows as pivots, P = Q^T). Refresh modes: "bug_fiber"
(new bases every block), "bug_every_k" (every ``every`` blocks), "static_basis" (block 0 only).
"""
from __future__ import annotations

import numpy as np

try:
    import mlx.core as mx
except ImportError:  # pragma: no cover
    mx = None

from .dlra_bug import basis_from_gram_rr, sample_partners
from .grouped_h2 import expand_groups, fiber_gram, lift, restrict, set_cache_limit
from .persistent_h2 import H2State, PersistentH2
from .qdeim import build_skeleton


class V3Engine:
    def __init__(self, layout, far: np.ndarray, rank: int, p: int, groups: int = 8, dtype=None,
                 s_blocks: int = 6, refresh: str = "bug_fiber", every: int = 2, kappa_max: float = 10.0,
                 chunk_mb: float = 64.0, cache_gb: float | None = 1.0, use_metal: bool = True, seed: int = 0,
                 contract_chunk: int = 16):
        self.dtype = dtype or mx.float32
        self.base = PersistentH2(layout, far, rank, dtype=self.dtype, use_metal=use_metal, seed=seed)
        self.b, self.m, self.r = self.base.b, self.base.m, self.base.r
        self.p = min(p, self.b)
        self.G = groups
        self.s_blocks = s_blocks
        self.refresh = refresh
        self.every = max(1, every)
        self.kappa_max = kappa_max
        self.chunk_mb = chunk_mb
        self.contract_chunk = contract_chunk  # channels per fused A+B+contraction pass (memory lifetime unit)
        self.real = self.base.real_np
        self.far = self.base.st.far_np
        self.blocks_done = 0
        self.Qz = self.sk_z = self.Qab = self.sk_ab = None
        self.diag = []
        self.prof = None  # set to {} to collect stage timings (ms)
        set_cache_limit(cache_gb)
        st = self.base.st
        M = self.m
        self.fu = st.far_pairs[:, 0]
        self.fv = st.far_pairs[:, 1]
        self.n_far = len(self.fu)
        fidx = np.full(M * M, -1, dtype=np.int64)
        fidx[st.far_flat] = np.arange(self.n_far)
        self.far_index = fidx  # flat (u, v) -> position in the compact far list
        self.far_tperm = mx.array(fidx[self.fv * M + self.fu].astype(np.int32))  # far index of (v, u)
        self.far_flat = self.base.far_flat

    # ------------------------------------------------------------------ helpers
    def _mx(self, x, dtype=None):
        return mx.array(np.ascontiguousarray(x, dtype=np.float32)).astype(dtype or self.dtype)

    def _skeleton(self, Q):
        sk = build_skeleton(Q, self.real, self.p, kappa_max=self.kappa_max)
        return dict(Q=self._mx(Q), P32=mx.array(sk.P), piv=sk.pivots, kappa=sk.kappa, guard=sk.guard_added)

    def _rows(self, Q: np.ndarray, piv: np.ndarray, idx: np.ndarray | None = None):
        """Rows piv[u] of Q[g, u] -> mx [G, M, p, r] (or gathered at clusters idx)."""
        R = np.take_along_axis(Q, piv[None, :, :, None].repeat(Q.shape[0], 0).repeat(Q.shape[-1], 3), axis=2)
        Rm = mx.array(R).astype(self.dtype)
        return Rm if idx is None else self._sel(Rm, idx)

    def _chunks(self, n_items, per_item_bytes):
        step = max(1, int(self.chunk_mb * 2 ** 20 // max(per_item_bytes, 1)))
        for i in range(0, n_items, step):
            yield slice(i, min(n_items, i + step))

    @staticmethod
    def _sel(arr, idx):
        return arr[:, mx.array(np.asarray(idx).astype(np.int32))]

    def _dense_core(self, core_g):
        """Compact far cores [F, c, r, r] -> dense [M*M, c, r, r] fp32 (zero at near pairs)."""
        M = self.m
        d = mx.zeros((M * M,) + core_g.shape[1:], dtype=mx.float32)
        return d.at[self.far_flat].add(core_g.astype(mx.float32))

    def energy(self, core) -> np.ndarray:
        e = np.array(mx.sum(core.astype(mx.float32) ** 2, axis=(1, 2, 3)))
        out = np.zeros(self.m * self.m)
        out[self.base.st.far_flat] = e
        return out.reshape(self.m, self.m)

    def _tick(self, name):
        if self.prof is None:
            return
        import time as _t
        mx.synchronize()
        now = _t.perf_counter()
        last = getattr(self, "_t_mark", None)
        if name is not None and last is not None:
            self.prof[name] = self.prof.get(name, 0.0) + (now - last) * 1e3
        self._t_mark = now

    @staticmethod
    def state_bytes(s: H2State) -> int:
        return s.near.nbytes + s.core.nbytes

    # ------------------------------------------------------------------ compression / decompression
    def compress(self, row_block, C: int) -> H2State:
        """Two streaming passes over block rows (grouped Gram of far rows and columns -> Qz, then
        projection of the far blocks); peak = one block row + the compressed state."""
        M, b, G = self.m, self.b, self.G
        gram = mx.zeros((G, M, b, b))
        for u in range(M):
            fv = np.flatnonzero(self.far[u])
            if not len(fv):
                continue
            zr = mx.array(row_block(u)).astype(mx.float32).reshape(b, M, b, C).transpose(1, 0, 2, 3)
            X = zr[mx.array(fv.astype(np.int32))]
            gram = gram.at[:, u].add(mx.sum(fiber_gram(X, G), axis=0))
            gram = gram.at[:, mx.array(fv.astype(np.int32))].add(fiber_gram(X, G, transpose=True).transpose(1, 0, 2, 3))
            mx.eval(gram)
        self.Qz = basis_from_gram_rr(gram, self.real, self.r)
        self.sk_z = self._skeleton(self.Qz)
        Q32 = self._mx(self.Qz, mx.float32)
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
        core = mx.concatenate(cores, 0) if cores else mx.zeros((0, C, self.r, self.r))
        state = H2State(mx.concatenate(near_rows, 0), core)
        mx.eval(state.near, state.core)
        return state

    def compress_dense(self, z_leaf) -> H2State:
        b = self.b
        return self.compress(lambda u: z_leaf[u * b:(u + 1) * b], z_leaf.shape[-1])

    def decompress(self, state: H2State):
        """Dense [N_pad, N_pad, C] (small N only)."""
        C = state.near.shape[-1]
        self.base.Qz = expand_groups(self._mx(self.Qz, mx.float32), C)
        return self.base.decompress(H2State(state.near, self._dense_core(state.core)))

    # ------------------------------------------------------------------ fibers -> bases
    def _fiber_bases(self, z: H2State, fiber_map, extra=None):
        """Evaluate ``fiber_map`` on full-height fibers z[u-rows, J_v] and transposed fibers
        z[J_u, v-columns] of sampled far pairs; grouped row-space Grams -> new bases (numpy)."""
        M, b, G = self.m, self.b, self.G
        us, vs = sample_partners(self.far, self.energy(z.core), self.s_blocks, seed=self.blocks_done)
        fi = mx.array(self.far_index[us * M + vs].astype(np.int32))
        sk = self.sk_z
        Rz = self._rows(self.Qz, sk["piv"])
        gram = mx.zeros((G, M, b, b))
        C = z.near.shape[-1]
        for sl in self._chunks(len(us), b * self.p * C * 4 * 8):
            u, v = us[sl], vs[sl]
            core = z.core[fi[sl]]
            fib = restrict(core, self._sel(sk["Q"], u), self._sel(Rz, v)).astype(self.dtype)  # [n, b, p, C]
            tfib = restrict(core, self._sel(Rz, u), self._sel(sk["Q"], v)).astype(self.dtype)  # [n, p, b, C]
            ef, et = extra(fi[sl], u, v) if extra is not None else (None, None)
            for out, outt in zip(fiber_map(fib, ef), fiber_map(tfib, et)):
                gram = gram.at[:, mx.array(u.astype(np.int32))].add(fiber_gram(out, G).transpose(1, 0, 2, 3))
                gram = gram.at[:, mx.array(v.astype(np.int32))].add(fiber_gram(outt, G, True).transpose(1, 0, 2, 3))
            mx.eval(gram)
        return basis_from_gram_rr(gram, self.real, self.r)

    def _refresh_due(self) -> bool:
        if self.refresh == "bug_fiber" or self.blocks_done == 0:
            return True
        if self.refresh == "bug_every_k":
            return self.blocks_done % self.every == 0
        if self.refresh == "static_basis":
            return False
        raise ValueError(self.refresh)

    # ------------------------------------------------------------------ stage A + B, per group
    @staticmethod
    def _chan_params(p, c0, c1):
        """Projection columns (a_p, a_g, b_p, b_g) of output channels c0..c1-1."""
        Ch = p.w_ab.shape[1] // 4
        cols = np.concatenate([np.arange(c0, c1) + k * Ch for k in range(4)])
        return p.w_ab[:, mx.array(cols.astype(np.int32))]

    def _group_params(self, p, g, Cg):
        return self._chan_params(p, g * Cg, (g + 1) * Cg)

    def channel_chunks(self, Ch):
        """(c0, c1, group) for the fused passes: at most ``contract_chunk`` channels, never across groups."""
        Cg = Ch // self.G
        cc = max(1, min(Cg, self.contract_chunk))
        while Cg % cc:
            cc -= 1
        return [(c0, c0 + cc, c0 // Cg) for c0 in range(0, Ch, cc)]

    @staticmethod
    def _ab_group(Z, p, w_g, mask=None):
        zn = mx.fast.layer_norm(Z, p.ln_in_w, p.ln_in_b, 1e-5)
        h = zn @ w_g
        c = w_g.shape[1] // 4
        a = mx.sigmoid(h[..., c:2 * c]) * h[..., :c]
        b = mx.sigmoid(h[..., 3 * c:]) * h[..., 2 * c:3 * c]
        if mask is not None:
            a, b = a * mask, b * mask
        return a, b

    def stage_ab(self, z: H2State, p) -> H2State:
        base, G = self.base, self.G
        Ch = p.w_ab.shape[1] // 4
        Cg = Ch // G
        if self.Qab is None or self._refresh_due():
            self.Qab = self._fiber_bases(z, lambda X, _: base._ab_entries(X, p))
            self.sk_ab = self._skeleton(self.Qab)
        sk = self.sk_ab
        Rz = self._rows(self.Qz, sk["piv"])
        Qab32 = self._mx(self.Qab, mx.float32)
        C = z.near.shape[-1]
        E = z.near.shape[0]
        y_near, y_core = [], []
        tick = self._tick
        tick(None)
        for c0, c1, g in self.channel_chunks(Ch):
            cw = c1 - c0
            w_g = self._chan_params(p, c0, c1)
            an, bn = [], []
            for sl in self._chunks(E, self.b * self.b * (C + 6 * cw) * 2 * 2):
                a, b = self._ab_group(z.near[sl], p, w_g, base.near_mask[sl])
                mx.eval(a, b)
                an.append(a)
                bn.append(b)
            an, bn = mx.concatenate(an, 0), mx.concatenate(bn, 0)
            tick("A: near a,b maps")
            Pg = sk["P32"][g:g + 1]
            ca, cb = [], []
            for sl in self._chunks(self.n_far, self.p * self.p * (C + 6 * cw) * 4 * 2):
                u, v = self.fu[sl], self.fv[sl]
                Zs = restrict(z.core[sl], self._sel(Rz, u), self._sel(Rz, v)).astype(self.dtype)
                a, b = self._ab_group(Zs, p, w_g)
                Pu, Pv = self._sel(Pg, u), self._sel(Pg, v)
                ca.append(lift(a.astype(mx.float32), Pu, Pv))
                cb.append(lift(b.astype(mx.float32), Pu, Pv))
                mx.eval(ca[-1], cb[-1])
            ca, cb = mx.concatenate(ca, 0), mx.concatenate(cb, 0)
            tick("A: far skeleton (restrict, map, lift)")
            if p.direction == "incoming":  # a^T b = (a^T)(b^T)^T: transpose the compressed states
                an, bn = an[base.tperm].swapaxes(1, 2), bn[base.tperm].swapaxes(1, 2)
                ca, cb = ca[self.far_tperm].swapaxes(-1, -2), cb[self.far_tperm].swapaxes(-1, -2)
            Qc = mx.repeat(Qab32[g:g + 1], cw, axis=0)  # [cw, M, b, r]
            A_, B_ = H2State(an, self._dense_core(ca)), H2State(bn, self._dense_core(cb))
            if self.prof is not None:
                mx.eval(A_.core, B_.core)
            tick("B: dense core scatter + transpose")
            y = base.contract(A_, B_, Qc)
            yc = y.core[self.far_flat]
            mx.eval(y.near, yc)
            if self.prof is not None:
                self._t_mark = __import__("time").perf_counter()
            y_near.append(y.near)
            y_core.append(yc)
            del an, bn, ca, cb, y
        out = H2State(mx.concatenate(y_near, -1), mx.concatenate(y_core, 1))
        mx.eval(out.near, out.core)
        return out

    # ------------------------------------------------------------------ stage C
    def stage_c(self, z: H2State, y: H2State, p) -> H2State:
        base = self.base
        C = z.near.shape[-1]
        skz_old, skab = self.sk_z, self.sk_ab
        if self._refresh_due():
            Rab_old = self._rows(self.Qab, skz_old["piv"])

            def extra(fi, u, v):  # y fibers at the same entries as the z fibers
                yc = y.core[fi]
                yf = restrict(yc, self._sel(skab["Q"], u), self._sel(Rab_old, v))
                yt = restrict(yc, self._sel(Rab_old, u), self._sel(skab["Q"], v))
                return yf.astype(self.dtype), yt.astype(self.dtype)

            Qnew = self._fiber_bases(z, lambda X, Y: (X + base._update_entries(X, Y, p),), extra=extra)
            sk_new = self._skeleton(Qnew)
        else:
            Qnew, sk_new = self.Qz, skz_old
        Rz = self._rows(self.Qz, sk_new["piv"])
        Ry = self._rows(self.Qab, sk_new["piv"])
        near = []
        E = z.near.shape[0]
        for sl in self._chunks(E, self.b * self.b * 3 * C * 2 * 2):
            o = z.near[sl] + base._update_entries(z.near[sl], y.near[sl], p)
            mx.eval(o)
            near.append(o)
        near = mx.concatenate(near, 0)
        mx.eval(near)
        z, y = H2State(None, z.core), H2State(None, y.core)  # near blocks no longer needed: release
        parts = []
        for sl in self._chunks(self.n_far, self.p * self.p * C * 4 * 6):
            u, v = self.fu[sl], self.fv[sl]
            Zs = restrict(z.core[sl], self._sel(Rz, u), self._sel(Rz, v))  # fp32
            Ys = restrict(y.core[sl], self._sel(Ry, u), self._sel(Ry, v)).astype(self.dtype)
            Zn = Zs + base._update_entries(Zs.astype(self.dtype), Ys, p).astype(mx.float32)
            parts.append(lift(Zn, self._sel(sk_new["P32"], u), self._sel(sk_new["P32"], v)))
            mx.eval(parts[-1])
        self.Qz, self.sk_z = Qnew, sk_new
        out = H2State(near, mx.concatenate(parts, 0))
        mx.eval(out.near, out.core)
        return out

    # ------------------------------------------------------------------ block / stack
    def block(self, z: H2State, p) -> H2State:
        """One block. The caller's reference is the only other owner of z; ``run`` hands ownership
        over so stage C can release z's near blocks early."""
        y = self.stage_ab(z, p)
        holder = [z]
        del z
        out = self._stage_c_owned(holder, y, p)
        del y
        fin = np.isfinite(self.sk_z["kappa"])
        self.diag.append(dict(kappa_max=float(self.sk_z["kappa"][fin].max()),
                              kappa_med=float(np.median(self.sk_z["kappa"][fin])),
                              guard=int(self.sk_z["guard"]), p_eff=int(self.sk_z["piv"].shape[1])))
        self.blocks_done += 1
        return out

    def _stage_c_owned(self, holder, y, p):
        z = holder.pop()
        return self.stage_c(z, y, p)

    def run(self, z: H2State, params: list, collect=None) -> H2State:
        """48-block (or any depth) stack; the state is passed through a one-element box so no stale
        reference keeps the previous state's near blocks alive."""
        box = [z]
        del z
        for l, p in enumerate(params):
            box.append(self._block_box(box, p))
            if collect is not None:
                collect(l, box[0])
        return box.pop()

    def _block_box(self, box, p):
        return self.block(box.pop(), p)
