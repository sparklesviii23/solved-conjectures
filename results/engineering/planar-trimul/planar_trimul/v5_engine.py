"""v5A: the v4 dense-equivalent block with a stall-free, gather-free contraction.

Same mathematics as v3 / v4 (r = p = b reproduces the dense block). Changes:
  * every static index list lives on the GPU (``v5_csr.CSRTables``, built once); the hot path uploads
    nothing and has no per-bucket Python loop: T2, T3, the far correction and the near x near projection
    term are each one ``mx.gather_mm`` over a flat list plus one segment sum;
  * a single far x far GEMM Z = PAc PBc^T (PAc = S_a on far pairs, RA = Q_u^T A_n Q_k on near pairs) serves
    both outputs. Far outputs are its blocks (plus the near x near correction). For a near output e = (u, v)
    the far x far term is recovered exactly from the same GEMM:
        T4c = Z[u, v] - Q_u^T M2 - M3 Q_v - sum_{k in N(u) & N(v)} RA[u,k] RB[v,k]^T,
    where M2 = sum_{k in N(u), (v,k) far} PA[u,k] S_b[v,k]^T and M3 = sum_{k in N(v), (u,k) far} S_a[u,k] PB[v,k]^T
    (the second (M r)^3 GEMM of v4 is gone);
  * the near output Y = T1 + (M2 + Q_u T4c) Q_v^T + Q_u M3 is one fused simdgroup kernel (``v5_metal``),
    written once in the channels-last layout stage C consumes;
  * the GEMM operands are built by one gather kernel (no zero fill / scatter-add / transpose copy);
  * one ``mx.eval`` per channel chunk; channel chunks of 16-64 channels; allocator cache capped;
  * optional factored far cores (``core_rank`` = k): every far core of the state and of y is stored as
    U V^T with U, V [F, C, r, k] (subspace iteration, two passes). Exact for k = r; it changes the model's
    numerics for k < r (drift measured in RESULTS_V5.md).
"""
from __future__ import annotations

import numpy as np

try:
    import mlx.core as mx
except ImportError:  # pragma: no cover
    mx = None

from .grouped_h2 import fiber_gram, lift, restrict
from .dlra_bug import basis_from_gram_rr, sample_partners
from .persistent_h2 import H2State
from .v4_engine import V4Engine
from .near_compress import NearStore, QuantNear
from .v5_csr import CSRTables
from .v5_metal import build_gl, extract, fused_near


# ----------------------------------------------------------------------------- factored cores
class FactoredCore:
    """Far cores X [F, C, r, r] stored as U V^T, U and V [F, C, r, k]."""

    def __init__(self, U, V):
        self.U, self.V = U, V
        self.shape = (U.shape[0], U.shape[1], U.shape[2], U.shape[2])
        self.dtype = U.dtype

    @property
    def nbytes(self):
        return self.U.nbytes + self.V.nbytes

    def full(self, sl=slice(None), dtype=mx.float32):
        return (self.U[sl].astype(dtype) @ self.V[sl].astype(dtype).swapaxes(-1, -2))

    def __getitem__(self, sl):
        return self.full(sl)

    def astype(self, dtype):
        return self.full(slice(None), dtype)


def factor_cores(X, k: int, iters: int = 2, store_dtype=mx.float32, seed: int = 0):
    """Best rank-k factors of every r x r matrix in X [..., r, r] by subspace iteration (GPU, no SVD)."""
    r = X.shape[-1]
    if k >= r:
        return X
    X = X.astype(mx.float32)
    # unit-norm copy: no underflow in the column norms of tiny (or zero) cores
    xn = mx.sqrt(mx.sum(X * X, axis=(-2, -1), keepdims=True))
    Xs = X / mx.maximum(xn, 1e-30)
    Om = mx.array(np.random.default_rng(seed).standard_normal((r, k)).astype(np.float32))

    def orth(Y):  # modified Gram-Schmidt on k columns, twice; columns below 1e-6 (relative) are dropped
        cols = []
        for j in range(k):
            v = Y[..., j:j + 1]
            for _ in range(2):
                for q in cols:
                    v = v - q * mx.sum(q * v, axis=-2, keepdims=True)
            nv = mx.sqrt(mx.sum(v * v, axis=-2, keepdims=True))
            v = mx.where(nv > 1e-6, v / mx.maximum(nv, 1e-6), 0.0)
            cols.append(v)
        return mx.concatenate(cols, -1)

    U = orth(Xs @ Om)
    for _ in range(iters):
        U = orth(Xs @ (Xs.swapaxes(-1, -2) @ U))
    V = X.swapaxes(-1, -2) @ U  # X ~ U U^T X = U V^T
    return FactoredCore(U.astype(store_dtype), V.astype(store_dtype))


class V5Engine(V4Engine):
    def __init__(self, *args, contract_chunk: int = 32, cache_mb: float | None = 256.0, far_gemm_dtype=None,
                 core_rank: int | None = None, fiber_chunk_mb: float = 96.0, sync_cuts: bool = True,
                 skel_once_mb: float = 384.0, factor_y: bool = True, y_core_dtype=None, **kw):
        kw.setdefault("near_kernel", "simdgroup")
        super().__init__(*args, contract_chunk=contract_chunk, cache_gb=None, **kw)
        if cache_mb is not None:
            mx.set_cache_limit(int(cache_mb * 2 ** 20))
        self.T = CSRTables(self.far)
        self.far_gemm_dtype = far_gemm_dtype or mx.float32
        self.core_rank = core_rank
        self.fiber_chunk_mb = fiber_chunk_mb
        self.sync_cuts = sync_cuts
        self.skel_once_mb = skel_once_mb
        self.factor_y = factor_y  # False: only the resident state is factored; y cores kept in y_core_dtype
        self.ydt = y_core_dtype or mx.float32
        self._wcols = {}

    # ------------------------------------------------------------------ helpers
    def _tick(self, name, *arrays):
        """Profiling hook: no-op unless ``self.prof`` is a dict (then it evaluates ``arrays`` and syncs)."""
        if self.prof is None:
            return
        if arrays:
            mx.eval(*arrays)
        super()._tick(name)

    def _cut(self, *arrays):
        """Graph cut point inside a channel chunk: synchronous (``sync_cuts``, lowest peak) or asynchronous."""
        (mx.eval if self.sync_cuts else mx.async_eval)(*arrays)

    def _chan_cols(self, Ch, c0, c1):
        key = (Ch, c0, c1)
        if key not in self._wcols:
            cols = np.concatenate([np.arange(c0, c1) + k * Ch for k in range(4)])
            self._wcols[key] = mx.array(cols.astype(np.int32))
        return self._wcols[key]

    def _Pfar(self, P32, g):
        """Lifting operators of every far pair for group g: Pu, Pv [1, F, r, p] (cached per skeleton)."""
        key = (id(P32), g)
        if getattr(self, "_pf_key", None) != key:
            Pg = P32[g:g + 1]
            self._pf = (Pg[:, self.T.far_u], Pg[:, self.T.far_v])  # [1, F, r, p]
            mx.eval(*self._pf)
            self._pf_key = key
        return self._pf

    @staticmethod
    def _ab_cf(Z, p, wT, cw, mask=None):
        """Near a, b maps in the contraction layout: Z [e, b, b, C] -> a, b [e, cw, b, b] (contiguous)."""
        e, b, _, C = Z.shape
        zn = mx.fast.layer_norm(Z, p.ln_in_w, p.ln_in_b, 1e-5)
        h = wT @ zn.reshape(e, b * b, C).swapaxes(-1, -2)  # [e, 4 cw, b b]
        a = mx.sigmoid(h[:, cw:2 * cw]) * h[:, :cw]
        bb = mx.sigmoid(h[:, 3 * cw:]) * h[:, 2 * cw:3 * cw]
        if mask is not None:
            m = mask.reshape(e, 1, b * b).astype(a.dtype)
            a, bb = a * m, bb * m
        return a.reshape(e, cw, b, b), bb.reshape(e, cw, b, b)

    def _store_core(self, X, is_y: bool = False):
        if is_y and not self.factor_y:
            return X.astype(self.ydt)
        if self.core_rank is not None and self.core_rank < self.r:
            return factor_cores(X, self.core_rank, store_dtype=self.cdt if self.cdt != mx.float16 else mx.float32)
        return X.astype(self.cdt)

    @staticmethod
    def state_bytes(s: H2State) -> int:
        return s.near.nbytes + s.core.nbytes

    # ------------------------------------------------------------------ contraction
    def contract_group_chunk(self, An, Bn, ca, cb, Qg):
        """An, Bn [E, cw, b, b] (entry dtype); ca, cb compact far cores [F, cw, r, r] fp32; Qg [M, b, r] fp32.
        Returns (near output [E, b, b, cw] entry dtype, far cores [F, cw, r, r] fp32)."""
        T, M, r, b = self.T, self.m, self.r, self.b
        E, cw = An.shape[0], An.shape[1]
        f32 = mx.float32
        pdt = self.proj_dtype
        Qp = Qg.astype(pdt)
        Qu, Qk = Qp[T.near_u], Qp[T.near_v]  # [E, b, r]

        def right(X, Qr):
            return (X.reshape(E, cw * b, b) @ Qr).reshape(E, cw, b, r)

        PA, PB = right(An, Qk), right(Bn, Qk)  # A_n Q_k  [E, cw, b, r]
        QuT = Qu.swapaxes(-1, -2)[:, None]  # [E, 1, r, b]
        LA = QuT @ An  # Q_u^T A_n  [E, cw, r, b] (broadcast batch, no transpose copy)
        LB = QuT @ Bn
        RA = (LA.reshape(E, cw * r, b) @ Qk).reshape(E, cw, r, r).astype(f32)
        RB = (LB.reshape(E, cw * r, b) @ Qk).reshape(E, cw, r, r).astype(f32)
        self._cut(PA, PB, LA, LB, RA, RB)  # graph cut point: bounded live set
        self._tick("B: projections", PA, PB, LA, LB, RA, RB)
        gdt = self.far_gemm_dtype
        Z = build_gl(ca, RA, T, gdt) @ build_gl(cb, RB, T, gdt).swapaxes(-1, -2)  # [cw, M r, M r]
        Yc = extract(Z, T.far_u, T.far_v, r)  # [F, cw, r, r] fp32
        Zn = extract(Z, T.near_u, T.near_v, r)  # [E, cw, r, r]
        self._tick("B: build + far GEMM + extract", Yc, Zn)
        del Z
        self._cut(Yc, Zn)
        bi = CSRTables.batch_index
        LA32, LB32 = LA.astype(f32).reshape(E * cw, r, b), LB.astype(f32).reshape(E * cw, r, b)
        del LA, LB
        RA_, RBt = RA.reshape(E * cw, r, r), RB.swapaxes(-1, -2).reshape(E * cw, r, r)
        if T.n_corr:
            ia, ib = bi(T.c_ea, cw), bi(T.c_eb, cw)
            corr = (mx.gather_mm(LA32, LB32.swapaxes(-1, -2), ia, ib) - mx.gather_mm(RA_, RBt, ia, ib))
            Yc = Yc.at[T.c_f].add(corr)
        Sbt = cb.swapaxes(-1, -2).reshape(-1, r, r)
        Saf = ca.reshape(-1, r, r)
        M2 = mx.zeros((E, cw, b, r), dtype=f32)
        if T.n_t2:
            M2 = M2.at[T.t2_e].add(mx.gather_mm(PA.astype(f32).reshape(E * cw, b, r), Sbt, bi(T.t2_ea, cw), bi(T.t2_fb, cw)))
        M3 = mx.zeros((E, cw, r, b), dtype=f32)
        if T.n_t3:
            PBt = PB.astype(f32).swapaxes(-1, -2).reshape(E * cw, r, b)
            M3 = M3.at[T.t3_e].add(mx.gather_mm(Saf, PBt, bi(T.t3_fa, cw), bi(T.t3_eb, cw)))
        del PB, LA32, LB32
        C1 = mx.zeros((E, cw, r, r), dtype=f32)
        if T.n_t1:
            C1 = C1.at[T.t1_e].add(mx.gather_mm(RA_, RBt, bi(T.t1_ea, cw), bi(T.t1_eb, cw)))
        Qu32, Qv32 = Qg[T.near_u][:, None], Qg[T.near_v][:, None]  # [E, 1, b, r]
        self._cut(Yc, M2, M3, C1)
        self._tick("B: corr, M2, M3, C1 (gather_mm)", Yc, M2, M3, C1)
        T4c = Zn - Qu32.swapaxes(-1, -2) @ M2 - M3 @ Qv32 - C1
        M2t = M2 + Qu32 @ T4c
        del M2, T4c, Zn, C1, RA_, RBt, RA, RB, PA
        rp = -(-r // 8) * 8
        if rp != r:
            M2t = mx.pad(M2t, [(0, 0), (0, 0), (0, 0), (0, rp - r)])
            M3 = mx.pad(M3, [(0, 0), (0, 0), (0, rp - r), (0, 0)])
            Qpad = mx.pad(Qg, [(0, 0), (0, 0), (0, rp - r)])
        else:
            Qpad = Qg
        self._tick("B: T4c, M2t, pad", M2t, M3, Qpad)
        kdt = An.dtype if An.dtype in (mx.float16, mx.float32) else mx.float32
        Yn = fused_near(An.astype(kdt), Bn.astype(kdt), M2t, M3, Qpad, T, out_dtype=self.dtype, far_dtype=f32)
        self._tick("B: fused near kernel", Yn)
        return Yn, Yc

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
        self._tick(None)
        F, pp = self.n_far, self.p
        stream = F * pp * pp * C * 2 > self.skel_once_mb * 2 ** 20  # skeleton too large to keep: F-chunked maps
        zsk_flat = None
        if not stream:
            zn_parts = []
            for sl in self._chunks(F, pp * pp * C * 4 * 3):
                u, v = self.fu[sl], self.fv[sl]
                Zs = restrict(z.core[sl], self._sel(Rz, u), self._sel(Rz, v)).astype(self.dtype)
                zn_parts.append(mx.fast.layer_norm(Zs, p.ln_in_w, p.ln_in_b, 1e-5))
                mx.eval(zn_parts[-1])
            zn_skel = mx.concatenate(zn_parts, 0) if len(zn_parts) > 1 else zn_parts[0]
            del zn_parts
            zsk_flat = zn_skel.reshape(F * pp * pp, C)
            del zn_skel
        self._tick("A: skeleton restrict + LN (once)")

        def skel_cores(wT, cw, g):
            """Far a, b cores of one channel chunk: skeleton map, lifted with the output basis."""
            Pu, Pv = self._Pfar(sk["P32"], g)
            if zsk_flat is not None:
                parts = [(slice(0, F), zsk_flat)]
            else:
                parts = []
                for sl in self._chunks(F, pp * pp * (C * 2 + 4 * cw * 6)):
                    Zs = restrict(z.core[sl], self._sel(Rz, self.fu[sl]), self._sel(Rz, self.fv[sl])).astype(self.dtype)
                    parts.append((sl, mx.fast.layer_norm(Zs, p.ln_in_w, p.ln_in_b, 1e-5).reshape(-1, C)))
            ca, cb = [], []
            for sl, zf in parts:
                n = sl.stop - sl.start
                h = (zf @ wT.T).reshape(n, pp, pp, 4 * cw)  # one flat GEMM, channel-last
                xa = (mx.sigmoid(h[..., cw:2 * cw]) * h[..., :cw]).astype(mx.float32)
                xb = (mx.sigmoid(h[..., 3 * cw:]) * h[..., 2 * cw:3 * cw]).astype(mx.float32)
                ca.append(lift(xa, Pu[:, sl], Pv[:, sl]))
                cb.append(lift(xb, Pu[:, sl], Pv[:, sl]))
                self._cut(ca[-1], cb[-1])
            if len(ca) == 1:
                return ca[0], cb[0]
            return mx.concatenate(ca, 0), mx.concatenate(cb, 0)

        y_near, y_core = [], []
        incoming = p.direction == "incoming"
        for c0, c1, g in self.channel_chunks(Ch):
            cw = c1 - c0
            wT = p.w_ab[:, self._chan_cols(Ch, c0, c1)].T  # [4 cw, C]
            an, bn = [], []
            for i, (e0, e1) in enumerate(z.near.bounds):
                a, b_ = self._ab_cf(z.near.get_chunk(i), p, wT, cw, base.near_mask[e0:e1])
                mx.eval(a, b_)  # synchronous: queuing every store chunk at once keeps all their temporaries live
                an.append(a)
                bn.append(b_)
            An = mx.concatenate(an, 0) if len(an) > 1 else an[0]  # [E, cw, b, b], contiguous
            Bn = mx.concatenate(bn, 0) if len(bn) > 1 else bn[0]
            del an, bn
            self._tick("A: near a,b maps (channel-major)", An, Bn)
            ca, cb = skel_cores(wT, cw, g)
            self._tick("A: skeleton maps + lift", ca, cb)
            if incoming:
                An = mx.contiguous(An[base.tperm].swapaxes(-1, -2))
                Bn = mx.contiguous(Bn[base.tperm].swapaxes(-1, -2))
                ca, cb = ca[self.far_tperm].swapaxes(-1, -2), cb[self.far_tperm].swapaxes(-1, -2)
            self._tick("A: incoming transposes", An, Bn, ca, cb)
            yn, yc = self.contract_group_chunk(An, Bn, ca, cb, Qab32[g])
            del An, Bn, ca, cb
            yc = self._store_core(yc, is_y=True)
            mx.eval(yn, *(yc.U, yc.V) if isinstance(yc, FactoredCore) else (yc,))
            self._tick(f"AB chunk (cw={cw})")
            y_near.append(yn)
            y_core.append(yc)
        del zsk_flat
        if isinstance(y_core[0], FactoredCore):
            core = FactoredCore(mx.concatenate([c.U for c in y_core], 1), mx.concatenate([c.V for c in y_core], 1))
        else:
            core = mx.concatenate(y_core, 1)
        return H2State(y_near, core)

    def _fiber_bases(self, z, fiber_map, extra=None):
        """Cross-fiber bases as in v3, batched: row fibers and (transposed) column fibers of each sampled
        far pair go through the entrywise map together, every output's grouped Gram is summed, and one
        scatter-add per chunk accumulates them at the owning clusters. Same Grams as v3 (same sampling)."""
        M, b, G = self.m, self.b, self.G
        us, vs = sample_partners(self.far, self.energy(z.core), self.s_blocks, seed=self.blocks_done)
        fi_np = self.far_index[us * M + vs]
        sk = self.sk_z
        Rz = self._rows(self.Qz, sk["piv"])
        C = z.near.shape[-1]
        gram = mx.zeros((M, G, b, b), dtype=mx.float32)
        step = max(1, int(self.fiber_chunk_mb * 2 ** 20 // (b * self.p * C * 24)))
        for i in range(0, len(us), step):
            u, v = us[i:i + step], vs[i:i + step]
            fi = mx.array(fi_np[i:i + step].astype(np.int32))
            core = z.core[fi]
            fib = restrict(core, self._sel(sk["Q"], u), self._sel(Rz, v)).astype(self.dtype)  # [n, b, p, C]
            tfib = restrict(core, self._sel(Rz, u), self._sel(sk["Q"], v)).astype(self.dtype)  # [n, p, b, C]
            X = mx.concatenate([fib, tfib.transpose(0, 2, 1, 3)], 0)
            ef = None
            if extra is not None:
                yf, yt = extra(fi, u, v)
                ef = mx.concatenate([yf, yt.transpose(0, 2, 1, 3)], 0)
            outs = fiber_map(X, ef)
            gsum = None
            for o in outs:
                if G == 1:  # no group transpose needed: [n, b, p C] rows directly
                    Xo = o.astype(mx.float32).reshape(o.shape[0], 1, b, -1)
                    gq = Xo @ Xo.swapaxes(-1, -2)
                else:
                    gq = fiber_gram(o, G)
                gsum = gq if gsum is None else gsum + gq
            gram = gram.at[mx.array(np.concatenate([u, v]).astype(np.int32))].add(gsum)
            mx.eval(gram)
        return basis_from_gram_rr(gram.transpose(1, 0, 2, 3), self.real, self.r)

    # ------------------------------------------------------------------ stage C (factored cores, fewer syncs)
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

            from .v4_engine import _CoreOnly
            Qnew = self._fiber_bases(_CoreOnly(z.core, C), lambda X, Y: (X + base._update_entries(X, Y, p),), extra=extra)
            sk_new = self._skeleton(Qnew)
        else:
            Qnew, sk_new = self.Qz, skz_old
        Rz = self._rows(self.Qz, sk_new["piv"])
        Ry = self._rows(self.Qab, sk_new["piv"])
        zs = z.near
        new_chunks = []
        for i, (e0, e1) in enumerate(zs.bounds):
            zn_ = zs.get_chunk(i)
            yn_ = mx.concatenate([part[e0:e1] for part in y.near], -1)
            o = zn_ + base._update_entries(zn_, yn_, p)
            o = QuantNear(o, self.near_bits) if self.near_bits < 16 else o
            mx.eval(o.w if isinstance(o, QuantNear) else o)
            new_chunks.append(o)
            zs.chunks[i] = None
            del zn_, yn_
        near = NearStore(new_chunks, zs.bounds, zs.shape, zs.dtype)
        y.near = None
        zc, yc = z.core, y.core
        z, y = None, None
        parts = []
        for sl in self._chunks(self.n_far, self.p * self.p * C * 4 * 6):
            u, v = self.fu[sl], self.fv[sl]
            Zs = restrict(zc[sl].astype(mx.float32), self._sel(Rz, u), self._sel(Rz, v))
            Ys = restrict(yc[sl].astype(mx.float32), self._sel(Ry, u), self._sel(Ry, v)).astype(self.dtype)
            Zn = Zs + base._update_entries(Zs.astype(self.dtype), Ys, p).astype(mx.float32)
            part = self._store_core(lift(Zn, self._sel(sk_new["P32"], u), self._sel(sk_new["P32"], v)))
            mx.eval(*(part.U, part.V) if isinstance(part, FactoredCore) else (part,))
            parts.append(part)
        self.Qz, self.sk_z = Qnew, sk_new
        if isinstance(parts[0], FactoredCore):
            core = FactoredCore(mx.concatenate([q.U for q in parts], 0), mx.concatenate([q.V for q in parts], 0))
            mx.eval(core.U, core.V)
        else:
            core = mx.concatenate(parts, 0) if len(parts) > 1 else parts[0]
            mx.eval(core)
        return H2State(near, core)

    # ------------------------------------------------------------------ compression with factored cores
    def compress(self, row_block, C: int) -> H2State:
        st = super().compress(row_block, C)
        if self.core_rank is not None and self.core_rank < self.r:
            core = st.core
            parts = []
            for sl in self._chunks(core.shape[0], C * self.r * self.r * 4 * 4):
                parts.append(factor_cores(core[sl], self.core_rank, store_dtype=mx.float32))
                mx.eval(parts[-1].U, parts[-1].V)
            st = H2State(st.near, FactoredCore(mx.concatenate([q.U for q in parts], 0),
                                               mx.concatenate([q.V for q in parts], 0)))
        return st

    def decompress(self, state: H2State):
        core = state.core.full() if isinstance(state.core, FactoredCore) else state.core
        return super().decompress(H2State(state.near, core))

    def energy(self, core) -> np.ndarray:
        """Far-core energies [M, M] (sampling weights of the fiber pass): one flat reduction."""
        if isinstance(core, FactoredCore):  # ||U V^T||_F^2 = sum (U^T U) * (V^T V)
            U, V = core.U.astype(mx.float32), core.V.astype(mx.float32)
            e = mx.sum((U.swapaxes(-1, -2) @ U) * (V.swapaxes(-1, -2) @ V), axis=(2, 3)).sum(1)
        else:
            x = core.reshape(core.shape[0], 1, -1).astype(mx.float32)
            e = (x @ x.swapaxes(-1, -2)).reshape(-1)  # row energies as a batched dot (faster than a row reduce)
        out = np.zeros(self.m * self.m)
        out[self.base.st.far_flat] = np.array(e)
        return out.reshape(self.m, self.m)


# ----------------------------------------------------------------------------- v5B (Level 2, not dense-equivalent)
def _alpert_v5():
    from .alpert_native import AlpertNative

    class AlpertV5(AlpertNative, V5Engine):
        """Fixed Legendre (Alpert) bases + the v5 contraction: no fiber pass, no basis construction.
        A different model from the dense block for r < b (see RESULTS_V4.md, section 7)."""

    return AlpertV5


AlpertV5 = _alpert_v5()
