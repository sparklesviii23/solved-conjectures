"""Small dense factorisations on the GPU (MLX runs inv, cholesky, qr and eigh on the CPU stream).

  chol_inv(A):    L^{-1} for symmetric positive definite A = L L^T, batched, one thread per matrix
  spd_inverse(A): A^{-1} = L^{-T} L^{-1}
  sym_eig(A):     eigenvalues (descending) and eigenvectors of symmetric A, two-sided Jacobi with the
                  round-robin ordering: n/2 disjoint rotations per round, one thread per rotation
  orthonormal(Y): Cholesky orthonormalisation, two passes

The kernels have no derivative. Callers pass stop-gradient inputs and put the derivative back with one
Newton step (see pairs.ridge_pinv) or with a product that is exact to first order (see krein.schoenberg).

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import mlx.core as mx

_CHOL = mx.fast.metal_kernel(
    name="kbc_chol_inv", input_names=["a"], output_names=["out"],
    source="""
        uint b = thread_position_in_grid.x;
        float L[N * N];
        float X[N * N];
        float tr = 0.0f;
        for (int i = 0; i < N; ++i) tr += a[b * N * N + i * N + i];
        float floor_ = 1e-7f * tr / N + 1e-30f;
        for (int j = 0; j < N; ++j) {
            float d = a[b * N * N + j * N + j];
            for (int k = 0; k < j; ++k) d -= L[j * N + k] * L[j * N + k];
            d = sqrt(max(d, floor_));
            L[j * N + j] = d;
            for (int i = j + 1; i < N; ++i) {
                float s = a[b * N * N + i * N + j];
                for (int k = 0; k < j; ++k) s -= L[i * N + k] * L[j * N + k];
                L[i * N + j] = s / d;
            }
        }
        for (int j = 0; j < N; ++j) {
            for (int i = 0; i < j; ++i) X[i * N + j] = 0.0f;
            X[j * N + j] = 1.0f / L[j * N + j];
            for (int i = j + 1; i < N; ++i) {
                float s = 0.0f;
                for (int k = j; k < i; ++k) s -= L[i * N + k] * X[k * N + j];
                X[i * N + j] = s / L[i * N + i];
            }
        }
        for (int i = 0; i < N * N; ++i) out[b * N * N + i] = X[i];
    """)

_JACOBI = mx.fast.metal_kernel(
    name="kbc_jacobi", input_names=["a"], output_names=["w", "v"],
    source="""
        uint b = threadgroup_position_in_grid.x;
        int t = (int)thread_position_in_threadgroup.x;
        threadgroup float A[N * N];
        uint off = b * N * N;
        for (int r = 2 * t; r < 2 * t + 2; ++r)
            for (int c = 0; c < N; ++c) {
                A[r * N + c] = a[off + r * N + c];
                v[off + r * N + c] = (r == c) ? 1.0f : 0.0f;
            }
        threadgroup_barrier(mem_flags::mem_threadgroup | mem_flags::mem_device);
        for (int sweep = 0; sweep < SWEEPS; ++sweep)
            for (int r = 0; r < N - 1; ++r) {
                int p = (t == 0) ? 0 : 1 + ((t - 1 + r) % (N - 1));
                int q = 1 + ((N - 2 - t + r) % (N - 1));
                if (p > q) { int h = p; p = q; q = h; }
                float app = A[p * N + p], aqq = A[q * N + q], apq = A[p * N + q];
                float c = 1.0f, s = 0.0f;
                if (abs(apq) > 1e-30f) {
                    float th = (aqq - app) / (2.0f * apq);
                    float tn = (th >= 0.0f ? 1.0f : -1.0f) / (abs(th) + sqrt(1.0f + th * th));
                    if (!isfinite(tn)) tn = 0.0f;
                    c = 1.0f / sqrt(1.0f + tn * tn);
                    s = tn * c;
                }
                threadgroup_barrier(mem_flags::mem_threadgroup);
                for (int k = 0; k < N; ++k) {
                    float x = A[k * N + p], y = A[k * N + q];
                    A[k * N + p] = c * x - s * y;
                    A[k * N + q] = s * x + c * y;
                    float vx = v[off + k * N + p], vy = v[off + k * N + q];
                    v[off + k * N + p] = c * vx - s * vy;
                    v[off + k * N + q] = s * vx + c * vy;
                }
                threadgroup_barrier(mem_flags::mem_threadgroup);
                for (int k = 0; k < N; ++k) {
                    float x = A[p * N + k], y = A[q * N + k];
                    A[p * N + k] = c * x - s * y;
                    A[q * N + k] = s * x + c * y;
                }
                threadgroup_barrier(mem_flags::mem_threadgroup);
            }
        for (int r = 2 * t; r < 2 * t + 2; ++r) w[b * N + r] = A[r * N + r];
    """)


def chol_inv(A: mx.array) -> mx.array:
    """L^{-1} (lower triangular) for A (B, n, n) symmetric positive definite."""
    B, n, _ = A.shape
    return _CHOL(inputs=[A], template=[("N", n)], grid=(B, 1, 1), threadgroup=(min(B, 32), 1, 1),
                 output_shapes=[A.shape], output_dtypes=[mx.float32])[0]


def spd_inverse(A: mx.array) -> mx.array:
    Li = chol_inv(A)
    return Li.swapaxes(-1, -2) @ Li


def sym_eig(A: mx.array, sweeps: int = 9):
    """(w, V) of symmetric A (n, n), n even, eigenvalues in descending order."""
    n = A.shape[-1]
    w, V = _JACOBI(inputs=[A[None]], template=[("N", n), ("SWEEPS", sweeps)], grid=(n // 2, 1, 1),
                   threadgroup=(n // 2, 1, 1), output_shapes=[(1, n), (1, n, n)],
                   output_dtypes=[mx.float32, mx.float32])
    o = mx.argsort(-w[0])
    return w[0][o], V[0][:, o]


def orthonormal(Y: mx.array) -> mx.array:
    """Orthonormal basis of the columns of Y (n, k): two Cholesky passes."""
    for _ in range(2):
        Y = Y * mx.rsqrt((Y * Y).sum(0, keepdims=True) + 1e-30)
        Y = Y @ chol_inv((Y.T @ Y)[None])[0].T
    return Y


# ------------------------------------------------------------------ sparse x low-rank contractions (no gather tensor)
_EDGE = mx.fast.metal_kernel(
    name="kbc_edge_dot", input_names=["u", "v", "nbr"], output_names=["out"],
    source="""
        uint m = thread_position_in_grid.x, i = thread_position_in_grid.y, c = thread_position_in_grid.z;
        uint N = u_shape[1], K = nbr_shape[1];
        const device float* a = u + (c * N + i) * P;
        const device float* b = v + (c * N + (uint)nbr[i * K + m]) * P;
        float s = 0.0f;
        for (int r = 0; r < P; ++r) s += a[r] * b[r];
        out[(c * N + i) * K + m] = s;
    """)

_SPLR = mx.fast.metal_kernel(
    name="kbc_sparse_lowrank", input_names=["s", "v", "nbr"], output_names=["out"],
    source="""
        uint i = thread_position_in_grid.x, c = thread_position_in_grid.y;
        uint N = v_shape[1], K = nbr_shape[1];
        float acc[P];
        for (int r = 0; r < P; ++r) acc[r] = 0.0f;
        const device float* w = s + (c * N + i) * K;
        for (uint m = 0; m < K; ++m) {
            float x = w[m];
            if (x == 0.0f) continue;
            const device float* b = v + (c * N + (uint)nbr[i * K + m]) * P;
            for (int r = 0; r < P; ++r) acc[r] += x * b[r];
        }
        for (int r = 0; r < P; ++r) out[(c * N + i) * P + r] = acc[r];
    """)


def edge_dot_raw(U, V, nbr):
    """sum_r U[c, i, r] V[c, nbr[i, m], r] for factors (C, N, p) -> (C, N, K)."""
    C, N, p = U.shape
    K = nbr.shape[1]
    return _EDGE(inputs=[U, V, nbr], template=[("P", p)], grid=(K, N, C), threadgroup=(K, 8, 1),
                 output_shapes=[(C, N, K)], output_dtypes=[mx.float32])[0]


def sparse_lowrank_raw(S, V, nbr):
    """sum_m S[c, i, m] V[c, nbr[i, m], r] for S (C, N, K), V (C, N, p) -> (C, N, p)."""
    C, N, p = V.shape
    return _SPLR(inputs=[S, V, nbr], template=[("P", p)], grid=(N, C, 1), threadgroup=(32, 1, 1),
                 output_shapes=[(C, N, p)], output_dtypes=[mx.float32])[0]


def _t(S, nbr, rev):
    """Values of the transposed sparse matrix on the same symmetric edge list."""
    return S[:, nbr, rev]


@mx.custom_function
def edge_dot(U, V, nbr, rev, valid):
    """valid * (U V^T) on the active edges."""
    return edge_dot_raw(U, V, nbr) * valid


@edge_dot.vjp
def _edge_dot_vjp(primals, ct, _):
    U, V, nbr, rev, valid = primals
    g = ct * valid
    return sparse_lowrank(g, V, nbr, rev, valid), sparse_lowrank(_t(g, nbr, rev) * valid, U, nbr, rev, valid), \
        mx.zeros_like(nbr), mx.zeros_like(rev), mx.zeros_like(valid)


@mx.custom_function
def sparse_lowrank(S, V, nbr, rev, valid):
    """(valid * S) V."""
    return sparse_lowrank_raw(S * valid, V, nbr)


@sparse_lowrank.vjp
def _sparse_lowrank_vjp(primals, ct, _):
    S, V, nbr, rev, valid = primals
    return edge_dot(ct, V, nbr, rev, valid), sparse_lowrank(_t(S * valid, nbr, rev) * valid, ct, nbr, rev, valid), \
        mx.zeros_like(nbr), mx.zeros_like(rev), mx.zeros_like(valid)


# ------------------------------------------------------------------ sparse x sparse on the triangle table
_TRI = mx.fast.metal_kernel(
    name="kbc_tri", input_names=["sa", "sb", "nbr", "ta", "tb", "tv"], output_names=["out"],
    source="""
        uint m = thread_position_in_grid.x, i = thread_position_in_grid.y, c = thread_position_in_grid.z;
        uint N = nbr_shape[0], K = nbr_shape[1], T = ta_shape[2];
        uint j = nbr[i * K + m], o = (i * K + m) * T;
        float s = 0.0f;
        for (uint t = 0; t < T; ++t)
            if (tv[o + t]) s += sa[(c * N + i) * K + ta[o + t]] * sb[(c * N + j) * K + tb[o + t]];
        out[(c * N + i) * K + m] = s;
    """)

_TRI_VJP = mx.fast.metal_kernel(
    name="kbc_tri_vjp", input_names=["ct", "sa", "sb", "nbr", "rev", "valid", "slot", "inc"], output_names=["ga", "gb"],
    source="""
        uint n = thread_position_in_grid.x, i = thread_position_in_grid.y, c = thread_position_in_grid.z;
        uint N = nbr_shape[0], K = nbr_shape[1];
        float a = 0.0f, b = 0.0f;
        for (uint m = 0; m < K; ++m) {
            if (!valid[i * K + m]) continue;
            uint j = nbr[i * K + m], r = rev[i * K + m];
            int l = slot[(i * K + m) * K + n];
            if (l < 0) continue;
            if (inc[(i * K + m) * K + n]) a += ct[(c * N + i) * K + m] * sb[(c * N + j) * K + l];
            if (inc[(j * K + r) * K + l]) b += ct[(c * N + j) * K + r] * sa[(c * N + j) * K + l];
        }
        ga[(c * N + i) * K + n] = a;
        gb[(c * N + i) * K + n] = b;
    """)


@mx.custom_function
def tri_dot(Sa, Sb, nbr, rev, valid, ta, tb, tv, slot, inc):
    """sum_t Sa[c, i, ta] Sb[c, nbr[i, m], tb] over the selected shared partners: (C, N, K)."""
    C, N, K = Sa.shape
    return _TRI(inputs=[Sa, Sb, nbr, ta, tb, tv], grid=(K, N, C), threadgroup=(K, 8, 1),
                output_shapes=[Sa.shape], output_dtypes=[mx.float32])[0]


@tri_dot.vjp
def _tri_dot_vjp(primals, ct, _):
    Sa, Sb, nbr, rev, valid, ta, tb, tv, slot, inc = primals
    C, N, K = Sa.shape
    ga, gb = _TRI_VJP(inputs=[ct, Sa, Sb, nbr, rev, valid, slot, inc], grid=(K, N, C), threadgroup=(K, 8, 1),
                      output_shapes=[Sa.shape, Sa.shape], output_dtypes=[mx.float32, mx.float32])
    return (ga, gb) + tuple(mx.zeros_like(x) for x in primals[2:])


@mx.custom_function
def edge_transpose(E, nbr, rev, valid):
    """E[nbr[i, m], rev[i, m]] on the active edges; E (N, K, C), valid (N, K, 1). Its own adjoint."""
    return E[nbr, rev] * valid


@edge_transpose.vjp
def _edge_transpose_vjp(primals, ct, _):
    _, nbr, rev, valid = primals
    return edge_transpose(ct * valid, nbr, rev, valid), mx.zeros_like(nbr), mx.zeros_like(rev), mx.zeros_like(valid)
