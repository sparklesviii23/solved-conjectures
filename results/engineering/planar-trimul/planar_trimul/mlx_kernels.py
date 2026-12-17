"""Stage 5A: Apple MLX implementation of the flat H^2 contraction (Metal GPU, FP32/FP16).

Mirrors ``H2Operator.__call__`` (outgoing convention, inputs in leaf order). The thin QR
and the r x r rotation (eigh of an s x s Gram matrix) run on the MLX CPU stream, because
MLX implements those factorizations on the CPU only; everything else runs on the GPU.
"""
from __future__ import annotations

import time

import numpy as np

try:
    import mlx.core as mx
except ImportError:  # pragma: no cover
    mx = None


def available() -> bool:
    return mx is not None


def dense_trimul(A, B):
    return A @ B.swapaxes(-1, -2)


class MLXH2:
    def __init__(self, op, dtype=None):
        """Build from a torch ``H2Operator`` (same plan, sketches and fallback)."""
        if mx is None:
            raise RuntimeError("mlx is not installed")
        self.dtype = dtype or mx.float32
        p = op.plan
        self.m, self.b, self.r, self.s = p.m, p.b, op.r, op.s
        self.basis = op.cfg.basis

        def arr(t):
            return mx.array(t.detach().cpu().float().numpy()).astype(self.dtype)

        self.far = arr(op.farf)
        self.has_far = mx.array(op.has_far.cpu().numpy())
        self.any_far = bool(op.has_far.any())
        self.om = [arr(sk.matrix()) for sk in (op.sk_rowA, op.sk_rowB, op.sk_colA, op.sk_colB)]
        self.fallback = arr(op.fallback)
        m = self.m
        def i32(t):
            return mx.array(t.cpu().numpy().astype(np.int32))

        # term 1: (u, v) pairs with K = N(u) & N(v); terms 2/3: rows u with K = N(u)
        self.pair_buckets = [(i32(kk[:, 0] * m + kk[:, 1]), i32(kk[:, 0:1] * m + K), i32(kk[:, 1:2] * m + K),
                              arr(mk)) for kk, K, mk in p.pair_buckets]
        self.row_buckets = [(i32(kk[:, 0]), i32(K), i32(kk[:, 0:1] * m + K), arr(mk)) for kk, K, mk in p.row_buckets]

    def _basis(self, Y, rows):
        Y = mx.where(self.has_far[None, :, None, None], Y, self.fallback[None])
        Q, _ = mx.linalg.qr(Y.astype(mx.float32), stream=mx.cpu)
        if self.basis == "qr" or self.r == Q.shape[-1]:
            return Q[..., : self.r].astype(self.dtype)
        Q = Q.astype(self.dtype)
        proj = Q.swapaxes(-1, -2) @ rows
        G = (proj @ proj.swapaxes(-1, -2)).astype(mx.float32)
        _, E = mx.linalg.eigh(G, stream=mx.cpu)
        E = E[..., ::-1][..., : self.r].astype(self.dtype)
        return Q @ E

    def __call__(self, A, B):
        C, n, _ = A.shape
        M, b, r, s = self.m, self.b, self.r, self.s
        Ab, Bb = A.reshape(C, M, b, M, b), B.reshape(C, M, b, M, b)
        Ablk = Ab.transpose(0, 1, 3, 2, 4).reshape(C, M * M, b, b)
        Bblk = Bb.transpose(0, 1, 3, 2, 4).reshape(C, M * M, b, b)
        # term 1: one GEMM of depth |N(u) & N(v)| b per pair (u, v)
        out = mx.zeros((C, M * M, b, b), dtype=A.dtype)
        for uv, fa, fb, mk in self.pair_buckets:
            n_, D = fa.shape
            Ag = mx.take(Ablk, fa.reshape(-1), axis=1).reshape(C, n_, D, b, b) * mk[None, :, :, None, None]
            Bg = mx.take(Bblk, fb.reshape(-1), axis=1).reshape(C, n_, D, b, b)
            Ag = Ag.transpose(0, 1, 3, 2, 4).reshape(C, n_, b, D * b)
            Bg = Bg.transpose(0, 1, 3, 2, 4).reshape(C, n_, b, D * b)
            out = out.at[:, uv].add(Ag @ Bg.swapaxes(-1, -2))
        Y = out.reshape(C, M, M, b, b).transpose(0, 1, 3, 2, 4).reshape(C, n, n)
        if not self.any_far:
            return Y
        Fm = self.far[None, :, None, :, None]
        Afar, Bfar = (Ab * Fm).reshape(C, n, n), (Bb * Fm).reshape(C, n, n)
        UA = self._basis((Afar @ self.om[0]).reshape(C, M, b, s), Afar.reshape(C, M, b, n))
        UB = self._basis((Bfar @ self.om[1]).reshape(C, M, b, s), Bfar.reshape(C, M, b, n))
        At, Bt = Afar.swapaxes(-1, -2), Bfar.swapaxes(-1, -2)
        Yc = (At @ self.om[2] + Bt @ self.om[3]).reshape(C, M, b, s)
        rows = mx.concatenate([At, Bt], -1).reshape(C, M, b, 2 * n) if self.basis == "svd" else At.reshape(C, M, b, n)
        V = self._basis(Yc, rows)
        Af5, Bf5 = Afar.reshape(C, M, b, M, b), Bfar.reshape(C, M, b, M, b)
        SA = mx.einsum("curkj,ckjt->cukrt", mx.einsum("cuir,cuikj->curkj", UA, Af5), V)
        SB = mx.einsum("curkj,ckjt->cukrt", mx.einsum("cuir,cuikj->curkj", UB, Bf5), V)

        def cross(Xblk, S_o, U_o):
            """rows u: [X[u, k] V[k]]_{k in N(u)} @ [S_o[v, k]^T U_o[v]^T]_{k in N(u)}"""
            W = mx.einsum("cvkqt,cvjq->cktvj", S_o, U_o).reshape(C, M, r, n)
            res = mx.zeros((C, M, b, n), dtype=A.dtype)
            for us, K, fk, mk in self.row_buckets:
                m_, D = K.shape
                Xn = mx.take(Xblk, fk.reshape(-1), axis=1).reshape(C, m_, D, b, b)
                Vg = mx.take(V, K.reshape(-1), axis=1).reshape(C, m_, D, b, r)
                Pn = (Xn @ Vg) * mk[None, :, :, None, None]
                Pn = Pn.transpose(0, 1, 3, 2, 4).reshape(C, m_, b, D * r)
                Wg = mx.take(W, K.reshape(-1), axis=1).reshape(C, m_, D * r, n)
                res = res.at[:, us].add(Pn @ Wg)
            return res.reshape(C, n, n)

        Y = Y + cross(Ablk, SB, UB) + cross(Bblk, SA, UA).swapaxes(-1, -2)
        SA2 = SA.transpose(0, 1, 3, 2, 4).reshape(C, M * r, M * r)
        SB2 = SB.transpose(0, 1, 3, 2, 4).reshape(C, M * r, M * r)
        core = (SA2 @ SB2.swapaxes(-1, -2)).reshape(C, M, r, M, r)
        X1 = mx.einsum("cuir,curvq->cuivq", UA, core)
        Y = Y + mx.einsum("cuivq,cvjq->cuivj", X1, UB).reshape(C, n, n)
        return Y


def bench(fn, *args, warmup: int = 3, reps: int = 10):
    """Median wall-clock ms and peak MLX memory (MB) of fn(*args)."""
    for _ in range(warmup):
        mx.eval(fn(*args))
    mx.reset_peak_memory()
    base = mx.get_active_memory()
    ts = []
    for _ in range(reps):
        t0 = time.perf_counter()
        mx.eval(fn(*args))
        ts.append((time.perf_counter() - t0) * 1e3)
    return float(np.median(ts)), (mx.get_peak_memory() - base) / 2 ** 20
