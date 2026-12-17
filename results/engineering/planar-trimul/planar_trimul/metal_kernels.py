"""Apple Silicon Metal kernels (``mx.fast.metal_kernel``) for the persistent H^2 contraction.

* ``sparse_near_trimul``: term 1 of the near outputs, Y[e] = sum_t A[ea_t] B[eb_t]^T over a CSR list of
  near-block pairs, per channel. One threadgroup per (output block, channel); each thread holds a 4 x 4
  register patch, K is streamed in 16-wide slices through threadgroup memory, fp32 accumulation for
  fp16 and bf16 inputs. Reads the near blocks in place: no gather or padding
  buffers (the MLX reference materializes an [n, C, b, D b] gather per bucket).
* ``core_contract``: Core[u, v, c] = sum_k P_A[u, k, c] P_B[v, k, c]^T with r x r tiles kept in
  threadgroup memory; one threadgroup per (u, v, c), one thread per output entry.
* ``project_blocks`` / ``reconstruct_blocks``: fused per-channel basis maps between channel-last far
  blocks [F, b, b, C] and cores [F, C, r, r] (Q_u^T X Q_v and Q_u S Q_v^T) without transposed copies.

Every kernel has an MLX reference (``*_reference``) and is checked against it in the tests.
"""
from __future__ import annotations

import numpy as np

try:
    import mlx.core as mx
except ImportError:  # pragma: no cover
    mx = None

TILE = 16

_NEAR_SRC = """
    // grid: (b/4, b/4, E*C), threadgroup (b/4, b/4, 1); each thread accumulates a 4 x 4 patch of the
    // b x b output block in registers; K is streamed in 16-wide slices through threadgroup memory.
    uint tx = thread_position_in_threadgroup.x;   // column patch
    uint ty = thread_position_in_threadgroup.y;   // row patch
    uint ec = threadgroup_position_in_grid.z;
    const int B_ = BS;
    const int NT = BS / 4;
    int C_ = dims[0];
    int e = ec / C_;
    int c = ec % C_;
    threadgroup float As[BS][17];
    threadgroup float Bs[BS][17];
    float acc[4][4];
    for (int a = 0; a < 4; ++a) for (int d = 0; d < 4; ++d) acc[a][d] = 0.0f;
    int t0 = offsets[e];
    int t1 = offsets[e + 1];
    uint lid = ty * NT + tx;
    for (int t = t0; t < t1; ++t) {
        long abase = ((long)ea[t] * C_ + c) * B_ * B_;
        long bbase = ((long)eb[t] * C_ + c) * B_ * B_;
        for (int k0 = 0; k0 < B_; k0 += 16) {
            for (uint idx = lid; idx < (uint)(B_ * 16); idx += NT * NT) {
                uint row = idx / 16, kk = idx % 16;
                As[row][kk] = (float)A[abase + (long)row * B_ + k0 + kk];
                Bs[row][kk] = (float)Bm[bbase + (long)row * B_ + k0 + kk];
            }
            threadgroup_barrier(mem_flags::mem_threadgroup);
            for (int k = 0; k < 16; ++k) {
                float av[4], bv[4];
                for (int a = 0; a < 4; ++a) av[a] = As[ty * 4 + a][k];
                for (int d = 0; d < 4; ++d) bv[d] = Bs[tx * 4 + d][k];
                for (int a = 0; a < 4; ++a) for (int d = 0; d < 4; ++d) acc[a][d] += av[a] * bv[d];
            }
            threadgroup_barrier(mem_flags::mem_threadgroup);
        }
    }
    long obase = ((long)e * C_ + c) * B_ * B_;
    for (int a = 0; a < 4; ++a) for (int d = 0; d < 4; ++d)
        out[obase + (long)(ty * 4 + a) * B_ + tx * 4 + d] = (T)acc[a][d];
"""

_CORE_SRC = """
    // grid: (r, r, M*M*C), threadgroup (r, r, 1); Core[u, v, c] = sum_k PA[u,k,c] PB[v,k,c]^T
    uint q = thread_position_in_threadgroup.x;
    uint p = thread_position_in_threadgroup.y;
    uint g = thread_position_in_grid.z;
    const int R_ = RS;
    int M_ = dims[0];
    int C_ = dims[1];
    int c = g % C_;
    int uv = g / C_;
    int u = uv / M_;
    int v = uv % M_;
    threadgroup float As[RS][RS + 1];
    threadgroup float Bs[RS][RS + 1];
    float acc = 0.0f;
    for (int k = 0; k < M_; ++k) {
        long abase = (((long)u * M_ + k) * C_ + c) * R_ * R_;
        long bbase = (((long)v * M_ + k) * C_ + c) * R_ * R_;
        As[p][q] = (float)PA[abase + p * R_ + q];
        Bs[p][q] = (float)PB[bbase + p * R_ + q];
        threadgroup_barrier(mem_flags::mem_threadgroup);
        for (int t = 0; t < R_; ++t) {
            acc += As[p][t] * Bs[q][t];
        }
        threadgroup_barrier(mem_flags::mem_threadgroup);
    }
    out[(((long)u * M_ + v) * C_ + c) * R_ * R_ + p * R_ + q] = (T)acc;
"""

_PROJECT_SRC = """
    // grid: (r, r, F*C), threadgroup (r, r, 1); S[f,c] = Qu[f,c]^T X[f,:,:,c] Qv[f,c]
    uint q = thread_position_in_threadgroup.x;
    uint p = thread_position_in_threadgroup.y;
    uint g = thread_position_in_grid.z;
    const int R_ = RS;
    const int B_ = BS;
    int C_ = dims[0];
    int f = g / C_;
    int c = g % C_;
    threadgroup float Qa[BS][RS + 1];
    threadgroup float Qb[BS][RS + 1];
    threadgroup float T_[RS][BS + 1];
    long qbase = ((long)f * C_ + c) * B_ * R_;
    for (int idx = p * R_ + q; idx < B_ * R_; idx += R_ * R_) {
        Qa[idx / R_][idx % R_] = (float)QU[qbase + idx];
        Qb[idx / R_][idx % R_] = (float)QV[qbase + idx];
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    // T[p, j] = sum_i Qu[i, p] X[i, j]   (each thread fills columns j = q, q + r, ...)
    long xbase = (long)f * B_ * B_ * C_;
    for (int j = q; j < B_; j += R_) {
        float s = 0.0f;
        for (int i = 0; i < B_; ++i) {
            s += Qa[i][p] * (float)X[xbase + ((long)i * B_ + j) * C_ + c];
        }
        T_[p][j] = s;
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    float acc = 0.0f;
    for (int j = 0; j < B_; ++j) {
        acc += T_[p][j] * Qb[j][q];
    }
    out[((long)f * C_ + c) * R_ * R_ + p * R_ + q] = (T)acc;
"""

_RECON_SRC = """
    // grid: (C, b, F*b) with threadgroup (min(C,32), 1, 1); X[f,i,j,c] = sum_pq Qu[f,c,i,p] S[f,c,p,q] Qv[f,c,j,q]
    uint c = thread_position_in_grid.x;
    uint i = thread_position_in_grid.y;
    uint fj = thread_position_in_grid.z;
    const int R_ = RS;
    const int B_ = BS;
    int C_ = dims[0];
    int f = fj / B_;
    int j = fj % B_;
    long qb = ((long)f * C_ + c) * B_ * R_;
    long sb = ((long)f * C_ + c) * R_ * R_;
    float acc = 0.0f;
    for (int p = 0; p < R_; ++p) {
        float t = 0.0f;
        for (int q = 0; q < R_; ++q) {
            t += (float)S[sb + p * R_ + q] * (float)QV[qb + j * R_ + q];
        }
        acc += (float)QU[qb + i * R_ + p] * t;
    }
    out[(((long)f * B_ + i) * B_ + j) * C_ + c] = (T)acc;
"""

_kernels: dict = {}


def _kernel(name, inputs, src):
    if name not in _kernels:
        _kernels[name] = mx.fast.metal_kernel(name=name, input_names=inputs, output_names=["out"], source=src)
    return _kernels[name]


# ----------------------------------------------------------------------------- near x near (term 1)
def near_csr(st):
    """CSR over near outputs e of the (a-block, b-block) index pairs with k in N(u) & N(v)."""
    if getattr(st, "_csr", None) is None:
        nid, near = st.near_id, ~st.far_np
        offs = [0]
        ea, eb = [], []
        for u, v in st.near_pairs:  # setup only
            ks = np.flatnonzero(near[u] & near[v])
            ea.extend(nid[u, ks])
            eb.extend(nid[v, ks])
            offs.append(len(ea))
        st._csr = (mx.array(np.array(offs, np.int32)), mx.array(np.array(ea, np.int32)),
                   mx.array(np.array(eb, np.int32)))
    return st._csr


def sparse_near_trimul(An, Bn, st):
    """An, Bn: [E, C, b, b] (channel-first near blocks). Returns [E, C, b, b]."""
    E, C, b, _ = An.shape
    if b % TILE:
        return sparse_near_trimul_reference(An, Bn, st)
    offs, ea, eb = near_csr(st)
    k = _kernel("near_trimul", ["A", "Bm", "offsets", "ea", "eb", "dims"], _NEAR_SRC)
    nt = b // 4
    out = k(inputs=[An, Bn, offs, ea, eb, mx.array([C], dtype=mx.int32)],
            template=[("T", An.dtype), ("BS", b)], grid=(nt, nt, E * C), threadgroup=(nt, nt, 1),
            output_shapes=[An.shape], output_dtypes=[An.dtype])[0]
    return out


def sparse_near_trimul_reference(An, Bn, st):
    offs, ea, eb = (np.array(x) for x in near_csr(st))
    E = An.shape[0]
    seg = np.repeat(np.arange(E), np.diff(offs))
    prod = An[mx.array(ea)] @ Bn[mx.array(eb)].swapaxes(-1, -2)
    out = mx.zeros(An.shape, dtype=An.dtype)
    return out.at[mx.array(seg.astype(np.int32))].add(prod)


# ----------------------------------------------------------------------------- core contraction
def core_contract(PA, PB, M: int):
    """PA, PB: [M*M, C, r, r] pair-major cores. Returns Core [M*M, C, r, r] with
    Core[u, v] = sum_k PA[u, k] PB[v, k]^T."""
    MM, C, r, _ = PA.shape
    k = _kernel("core_contract", ["PA", "PB", "dims"], _CORE_SRC)
    return k(inputs=[PA, PB, mx.array([M, C], dtype=mx.int32)], template=[("T", PA.dtype), ("RS", r)],
             grid=(r, r, MM * C), threadgroup=(r, r, 1), output_shapes=[PA.shape], output_dtypes=[PA.dtype])[0]


def core_contract_reference(PA, PB, M: int):
    MM, C, r, _ = PA.shape

    def gl(x):
        return x.reshape(M, M, C, r, r).transpose(2, 0, 3, 1, 4).reshape(C, M * r, M * r)

    Y = gl(PA) @ gl(PB).swapaxes(-1, -2)
    return Y.reshape(C, M, r, M, r).transpose(1, 3, 0, 2, 4).reshape(MM, C, r, r)


# ----------------------------------------------------------------------------- basis maps
def project_blocks(X, qu, qv):
    """X [F, b, b, C] channel-last, qu, qv [F, C, b, r] -> [F, C, r, r]."""
    F, b, _, C = X.shape
    r = qu.shape[-1]
    k = _kernel("project_blocks", ["X", "QU", "QV", "dims"], _PROJECT_SRC)
    return k(inputs=[X, qu, qv, mx.array([C], dtype=mx.int32)], template=[("T", X.dtype), ("RS", r), ("BS", b)],
             grid=(r, r, F * C), threadgroup=(r, r, 1), output_shapes=[(F, C, r, r)], output_dtypes=[X.dtype])[0]


def project_blocks_reference(X, qu, qv):
    return (qu.swapaxes(-1, -2) @ X.transpose(0, 3, 1, 2)) @ qv


def reconstruct_blocks(S, qu, qv):
    """S [F, C, r, r], qu, qv [F, C, b, r] -> channel-last [F, b, b, C]."""
    F, C, r, _ = S.shape
    b = qu.shape[2]
    tx = 32 if C % 32 == 0 else 1
    k = _kernel("reconstruct_blocks", ["S", "QU", "QV", "dims"], _RECON_SRC)
    return k(inputs=[S, qu, qv, mx.array([C], dtype=mx.int32)], template=[("T", S.dtype), ("RS", r), ("BS", b)],
             grid=(C, b, F * b), threadgroup=(tx, 1, 1), output_shapes=[(F, b, b, C)], output_dtypes=[S.dtype])[0]


def reconstruct_blocks_reference(S, qu, qv):
    return ((qu @ S) @ qv.swapaxes(-1, -2)).transpose(0, 2, 3, 1)
