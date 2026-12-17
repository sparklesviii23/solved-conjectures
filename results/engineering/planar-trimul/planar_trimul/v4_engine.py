"""v4A: the v3 dense-equivalent block with a profile-driven contraction and resident-memory options.

Changes against v3 (all exact; r = p = b still reproduces the dense block):
  * the far skeleton is restricted and LayerNorm-ed once per block (fp16 [F, p, p, C]) instead of once
    per 16-channel chunk;
  * inside a channel chunk the basis is shared, so the near projections A_n Q, Q^T A_n, Q^T A_n Q and the
    near-output expansions are single GEMMs with (chunk x b) rows per near pair;
  * term T4 of the near outputs, sum_k S_a[u,k] S_b[v,k]^T, comes from a second (M r) x (M r) core GEMM
    and a gather instead of an [E, M, C, r, r] gather per chunk;
  * optional Metal simdgroup_matrix near x near kernel (``near_kernel="simdgroup"``);
  * per-block rank / fiber schedules (``rank_schedule``, ``s_schedule``) and exact early blocks;
  * resident-state options: far cores in fp32 or bf16 (no fp16 overflow either way), near blocks in
    fp16 or MLX affine int8 / int4 (``near_bits``), stage C streams z -> z' so at most z, y and one chunk
    of z' are live.
"""
from __future__ import annotations

import numpy as np

try:
    import mlx.core as mx
except ImportError:  # pragma: no cover
    mx = None

from .grouped_h2 import lift, restrict
from .persistent_h2 import H2State, _pair_contract
from .v3_engine import V3Engine
from .near_compress import NearStore, QuantNear, hadamard  # noqa: F401


class V4Engine(V3Engine):
    def __init__(self, *args, near_kernel: str = "simdgroup", core_dtype=None, near_bits: int = 16,
                 rank_schedule=None, s_schedule=None, exact_early: int = 0, hadamard_quant: bool = False, **kw):
        super().__init__(*args, **kw)
        QuantNear.ROTATE = hadamard_quant
        self.near_kernel = near_kernel
        self.cdt = core_dtype or mx.float32
        self.base.core_dtype = self.cdt
        self.near_bits = near_bits
        self.rank_schedule = rank_schedule  # callable(block index) -> (r, p) or None
        self.s_schedule = s_schedule  # callable(block index) -> s_blocks or None
        self.exact_early = exact_early
        self.proj_dtype = self.dtype

    # ------------------------------------------------------------------ near state access
    def _store_rows(self):
        return max(1, int(32 * 2 ** 20 // (self.b * self.b * self._C * 2)))

    def _pack_near(self, near):
        return NearStore.from_array(near, self._store_rows(), self.near_bits)

    # ------------------------------------------------------------------ contraction (shared chunk basis)
    def contract_group_chunk(self, an, bn, ca, cb, Qg):
        """y = a b^T for one channel chunk whose channels share the basis Qg [M, b, r] (fp32 math).
        an, bn: near [E, b, b, cw]; ca, cb: compact far cores [F, cw, r, r]."""
        base, st, M, r = self.base, self.base.st, self.m, self.r
        E = st.n_near
        b = self.b
        cw = an.shape[-1]
        cd = self.cdt
        f32 = mx.float32
        pdt = self.proj_dtype  # near projections in the entry dtype (GEMMs accumulate in fp32)
        Qg = Qg.astype(f32)
        Qp = Qg.astype(pdt)
        Qu, Qk = Qp[base.near_u], Qp[base.near_v]  # [E, b, r]
        An = an.transpose(0, 3, 1, 2).astype(pdt)  # [E, cw, b, b]
        Bn = bn.transpose(0, 3, 1, 2).astype(pdt)

        def right(X, Qr):  # X [E, cw, b, b] @ Qr [E, b, r] per channel -> [E, cw, b, r]
            return (X.reshape(E, cw * b, b) @ Qr).reshape(E, cw, b, r)

        def left_t(X, Ql):  # Ql^T X per channel -> [E, cw, r, b]
            return right(X.swapaxes(-1, -2), Ql).swapaxes(-1, -2)

        PA, PB = right(An, Qk), right(Bn, Qk)
        LA, LB = left_t(An, Qu), left_t(Bn, Qu)
        RA = (LA.reshape(E, cw * r, b) @ Qk).reshape(E, cw, r, r)
        RB = (LB.reshape(E, cw * r, b) @ Qk).reshape(E, cw, r, r)
        mx.eval(PA, PB, LA, LB, RA, RB)
        self._tick("B: near projections (fat GEMM)")
        Sa_d, Sb_d = self._dense_core(ca), self._dense_core(cb)  # [M*M, cw, r, r] fp32
        PAc = Sa_d.at[base.near_flat].add(RA.astype(f32))
        PBc = Sb_d.at[base.near_flat].add(RB.astype(f32))

        def gl(c):
            return c.reshape(M, M, cw, r, r).transpose(2, 0, 3, 1, 4).reshape(cw, M * r, M * r)

        def back(Y):
            return Y.reshape(cw, M, r, M, r).transpose(1, 3, 0, 2, 4).reshape(M * M, cw, r, r)

        Yc = back(gl(PAc) @ gl(PBc).swapaxes(-1, -2))
        T4c = back(gl(Sa_d) @ gl(Sb_d).swapaxes(-1, -2))[base.near_flat]  # [E, cw, r, r]
        mx.eval(Yc, T4c)
        self._tick("B: far core GEMMs (M r)^3 x2")
        if st.corr_buckets:
            corr, keys = [], []
            for kk_all, K_all, msk_all in st.corr_buckets:
                D = K_all.shape[1]
                step = max(1, int(64 * 2 ** 20 // (D * cw * r * b * 4 * 3)))
                for i in range(0, len(kk_all), step):
                    kk, K, msk = kk_all[i:i + step], K_all[i:i + step], msk_all[i:i + step]
                    uv = st.corr_pairs[kk]
                    ea = mx.array(st.near_id[uv[:, 0:1], K].astype(np.int32))
                    eb = mx.array(st.near_id[uv[:, 1:2], K].astype(np.int32))
                    mk = mx.array(msk)[:, :, None, None, None]
                    c_ = (_pair_contract(LA[ea] * mk.astype(LA.dtype), LB[eb]).astype(f32)
                          - _pair_contract(RA[ea] * mk.astype(RA.dtype), RB[eb]).astype(f32))
                    mx.eval(c_)
                    corr.append(c_)
                    keys.append(uv[:, 0] * M + uv[:, 1])
            Yc = Yc.at[mx.array(np.concatenate(keys).astype(np.int32))].add(mx.concatenate(corr, 0))
        Yc = (Yc * base.far_flat_mask[:, None, None, None])[self.far_flat]
        mx.eval(Yc)
        self._tick("B: far correction")
        if self.near_kernel == "simdgroup":
            from .simdgroup_metal import simd_near_trimul
            Yn = simd_near_trimul(an.transpose(0, 3, 1, 2), bn.transpose(0, 3, 1, 2), st).astype(f32)
        else:
            Yn = base._near_t1(an.transpose(0, 3, 1, 2), bn.transpose(0, 3, 1, 2)).astype(f32)
        mx.eval(Yn)
        self._tick("B: near T1 kernel")
        nu, nv = st.near_pairs[:, 0], st.near_pairs[:, 1]
        Sa = Sa_d.reshape(M, M, cw, r, r)
        Sb = Sb_d.reshape(M, M, cw, r, r)
        for keys_, K, msk in st.t2_buckets:  # (sum_{k in N(u)} PA[u,k] Sb[v,k]^T) Q_v^T
            u, v = nu[keys_], nv[keys_]
            n = len(keys_)
            ea = mx.array(st.near_id[u[:, None], K].astype(np.int32))
            sbg = Sb[mx.array(v[:, None].astype(np.int32)), mx.array(K.astype(np.int32))]
            t = _pair_contract(PA[ea].astype(f32) * mx.array(msk)[:, :, None, None, None], sbg)  # [n, cw, b, r]
            t = (t.reshape(n, cw * b, r) @ Qg[mx.array(v.astype(np.int32))].swapaxes(-1, -2)).reshape(n, cw, b, b)
            Yn = Yn.at[mx.array(keys_.astype(np.int32))].add(t)
            mx.eval(Yn)
        self._tick("B: near T2")
        for keys_, K, msk in st.t3_buckets:  # Q_u (sum_{k in N(v)} Sa[u,k] PB[v,k]^T)
            u, v = nu[keys_], nv[keys_]
            n = len(keys_)
            eb = mx.array(st.near_id[v[:, None], K].astype(np.int32))
            sag = Sa[mx.array(u[:, None].astype(np.int32)), mx.array(K.astype(np.int32))]
            t = _pair_contract(sag * mx.array(msk)[:, :, None, None, None], PB[eb].astype(f32))  # [n, cw, r, b]
            t = (t.swapaxes(-1, -2).reshape(n, cw * b, r) @ Qg[mx.array(u.astype(np.int32))].swapaxes(-1, -2))
            Yn = Yn.at[mx.array(keys_.astype(np.int32))].add(t.reshape(n, cw, b, b).swapaxes(-1, -2))
            mx.eval(Yn)
        self._tick("B: near T3")
        Qu32, Qk32 = Qg[base.near_u], Qg[base.near_v]
        X = (T4c.reshape(E, cw * r, r) @ Qk32.swapaxes(-1, -2)).reshape(E, cw, r, b)  # T4c Q_v^T
        X = (X.swapaxes(-1, -2).reshape(E, cw * b, r) @ Qu32.swapaxes(-1, -2)).reshape(E, cw, b, b).swapaxes(-1, -2)
        Yn = Yn + X
        out_near = Yn.transpose(0, 2, 3, 1).astype(self.dtype)
        mx.eval(out_near)
        self._tick("B: near T4 (from core GEMM)")
        return out_near, Yc.astype(self.cdt)

    # ------------------------------------------------------------------ stage A + B
    def stage_ab(self, z: H2State, p) -> H2State:
        base = self.base
        Ch = p.w_ab.shape[1] // 4
        if self.Qab is None or self._refresh_due():
            self.Qab = self._fiber_bases_v4(z, lambda X, _: base._ab_entries(X, p))
            self.sk_ab = self._skeleton(self.Qab)
        sk = self.sk_ab
        Rz = self._rows(self.Qz, sk["piv"])
        Qab32 = self._mx(self.Qab, mx.float32)
        C = self._C
        E = self.base.st.n_near
        self._tick(None)
        # far skeleton restricted and normalized once per block
        zn_parts = []
        for sl in self._chunks(self.n_far, self.p * self.p * C * 4 * 3):
            u, v = self.fu[sl], self.fv[sl]
            Zs = restrict(z.core[sl], self._sel(Rz, u), self._sel(Rz, v)).astype(self.dtype)
            zn = mx.fast.layer_norm(Zs, p.ln_in_w, p.ln_in_b, 1e-5)
            mx.eval(zn)
            zn_parts.append(zn)
        zn_skel = mx.concatenate(zn_parts, 0)
        del zn_parts
        mx.eval(zn_skel)
        self._tick("A: skeleton restrict + LN (once)")
        y_near, y_core = [], []
        for c0, c1, g in self.channel_chunks(Ch):
            cw = c1 - c0
            w_g = self._chan_params(p, c0, c1)
            an, bn = [], []
            for i, (e0, e1) in enumerate(z.near.bounds):
                a, b = self._ab_group(z.near.get_chunk(i), p, w_g, base.near_mask[e0:e1])
                mx.eval(a, b)
                an.append(a)
                bn.append(b)
            an, bn = mx.concatenate(an, 0), mx.concatenate(bn, 0)
            self._tick("A: near a,b maps")
            h = zn_skel @ w_g
            ca_ = mx.sigmoid(h[..., cw:2 * cw]) * h[..., :cw]
            cb_ = mx.sigmoid(h[..., 3 * cw:]) * h[..., 2 * cw:3 * cw]
            Pg = sk["P32"][g:g + 1]
            ca = lift(ca_.astype(mx.float32), self._sel(Pg, self.fu), self._sel(Pg, self.fv))
            cb = lift(cb_.astype(mx.float32), self._sel(Pg, self.fu), self._sel(Pg, self.fv))
            mx.eval(ca, cb)
            del h, ca_, cb_
            self._tick("A: skeleton map + lift")
            if p.direction == "incoming":
                an, bn = an[base.tperm].swapaxes(1, 2), bn[base.tperm].swapaxes(1, 2)
                ca, cb = ca[self.far_tperm].swapaxes(-1, -2), cb[self.far_tperm].swapaxes(-1, -2)
            yn, yc = self.contract_group_chunk(an, bn, ca, cb, Qab32[g])
            y_near.append(yn)
            y_core.append(yc)
            del an, bn, ca, cb
        del zn_skel
        out = H2State(y_near, mx.concatenate(y_core, 1))  # y near stays as channel parts
        mx.eval(out.core)
        return out

    def _fiber_bases_v4(self, z, fiber_map, extra=None):
        return self._fiber_bases(_CoreOnly(z.core, self._C), fiber_map, extra)

    # ------------------------------------------------------------------ stage C, streamed near update
    def stage_c(self, z: H2State, y: H2State, p) -> H2State:
        base = self.base
        C = self._C
        skz_old, skab = self.sk_z, self.sk_ab
        if self._refresh_due():
            Rab_old = self._rows(self.Qab, skz_old["piv"])

            def extra(fi, u, v):
                yc = y.core[fi]
                yf = restrict(yc, self._sel(skab["Q"], u), self._sel(Rab_old, v))
                yt = restrict(yc, self._sel(Rab_old, u), self._sel(skab["Q"], v))
                return yf.astype(self.dtype), yt.astype(self.dtype)

            Qnew = self._fiber_bases(_CoreOnly(z.core, C), lambda X, Y: (X + base._update_entries(X, Y, p),), extra=extra)
            sk_new = self._skeleton(Qnew)
        else:
            Qnew, sk_new = self.Qz, skz_old
        Rz = self._rows(self.Qz, sk_new["piv"])
        Ry = self._rows(self.Qab, sk_new["piv"])
        zs = z.near  # NearStore: consumed chunk by chunk
        new_chunks = []
        for i, (e0, e1) in enumerate(zs.bounds):
            zn_ = zs.get_chunk(i)
            yn_ = mx.concatenate([part[e0:e1] for part in y.near], -1)
            o = zn_ + base._update_entries(zn_, yn_, p)
            o = QuantNear(o, self.near_bits) if self.near_bits < 16 else o
            mx.eval(o.w if isinstance(o, QuantNear) else o)
            new_chunks.append(o)
            zs.chunks[i] = None  # release the consumed z chunk (the caller's reference is the same store)
            del zn_, yn_
        near = NearStore(new_chunks, zs.bounds, zs.shape, zs.dtype)
        z, y = H2State(None, z.core), H2State(None, y.core)
        parts = []
        for sl in self._chunks(self.n_far, self.p * self.p * C * 4 * 6):
            u, v = self.fu[sl], self.fv[sl]
            Zs = restrict(z.core[sl].astype(mx.float32), self._sel(Rz, u), self._sel(Rz, v))
            Ys = restrict(y.core[sl].astype(mx.float32), self._sel(Ry, u), self._sel(Ry, v)).astype(self.dtype)
            Zn = Zs + base._update_entries(Zs.astype(self.dtype), Ys, p).astype(mx.float32)
            parts.append(lift(Zn, self._sel(sk_new["P32"], u), self._sel(sk_new["P32"], v)).astype(self.cdt))
            mx.eval(parts[-1])
        self.Qz, self.sk_z = Qnew, sk_new
        out = H2State(near, mx.concatenate(parts, 0))
        mx.eval(out.core)
        return out

    # ------------------------------------------------------------------ schedules
    def block(self, z: H2State, p) -> H2State:
        self._C = z.near.shape[-1]
        if any(c is None for c in z.near.chunks):
            raise RuntimeError("near store already consumed: a state can be advanced only once")
        if self.rank_schedule is not None:
            r, pp = self.rank_schedule(self.blocks_done)
            self.set_rank(r, pp)
        if self.s_schedule is not None:
            self.s_blocks = self.s_schedule(self.blocks_done)
        return super().block(z, p)

    def set_rank(self, r: int, p: int):
        """Change the rank between blocks: the state is re-expressed in the truncated / extended basis at
        the next stage C (bases are rebuilt every block), so only the working rank changes here."""
        r = min(r, self.b)
        if r == self.r:
            self.p = min(p, self.b)
            return
        # project the current state cores to the new rank: new basis = old basis truncated / zero-extended
        self.r = self.base.r = r
        self.p = min(p, self.b)

    def compress(self, row_block, C: int) -> H2State:
        self._C = C
        st = super().compress(row_block, C)
        st = H2State(self._pack_near(st.near), st.core.astype(self.cdt))
        mx.eval(st.core)
        return st

    def decompress(self, state: H2State):
        return super().decompress(H2State(state.near.full(), state.core.astype(mx.float32)))

    @staticmethod
    def state_bytes(s: H2State) -> int:
        return s.near.nbytes + s.core.nbytes


class _CoreOnly(H2State):
    """A state view with only far cores (used by the fiber pass, which never reads near blocks)."""

    def __init__(self, core, C):
        super().__init__(_FakeNear(C), core)


class _FakeNear:
    def __init__(self, C):
        self.shape = (0, 0, 0, C)


