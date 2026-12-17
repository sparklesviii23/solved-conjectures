"""v5 Metal kernels (``mx.fast.metal_kernel``; ``<metal_simdgroup_matrix>`` for the near output).

fused_near   Y[e, c] = sum_{t in t1(e)} A[ea_t, c] B[eb_t, c]^T + M2t[e, c] Q_v^T + Q_u M3[e, c]
             (T1 + T2 + T3 + T4 of the near outputs in one pass; fp32 accumulation in simdgroup_float8x8,
             written once, channels-last [E, b, b, cw], so stage C reads it without a transpose).
build_gl     compact far cores (+ near projections RA at near pairs) -> the [cw, M r, M r] operand of the
             far x far GEMM in one gather pass (no zero fill, no scatter-add, no 5-D transpose copy).
extract      [cw, M r, M r] GEMM output -> [P, cw, r, r] blocks at the listed pairs (far outputs, near pairs).
"""
from __future__ import annotations

try:
    import mlx.core as mx
except ImportError:  # pragma: no cover
    mx = None

_HDR = "#include <metal_simdgroup_matrix>\nusing namespace metal;\n"

_FUSED = """
    const int B_ = BS;
    const int NT = BS / 16;
    uint sg = simdgroup_index_in_threadgroup;
    uint tid = thread_position_in_threadgroup.x;
    uint ec = threadgroup_position_in_grid.x;
    int C_ = dims[0];
    int e = ec / C_;
    int c = ec % C_;
    int ti = sg / NT;
    int tj = sg % NT;
    threadgroup float stg[NT * NT * 256];
    simdgroup_float8x8 acc00 = make_filled_simdgroup_matrix<float, 8, 8>(0.0f);
    simdgroup_float8x8 acc01 = make_filled_simdgroup_matrix<float, 8, 8>(0.0f);
    simdgroup_float8x8 acc10 = make_filled_simdgroup_matrix<float, 8, 8>(0.0f);
    simdgroup_float8x8 acc11 = make_filled_simdgroup_matrix<float, 8, 8>(0.0f);
    {
    MAT a0, a1, b0, b1;
    int t0 = ptr[e];
    int t1 = ptr[e + 1];
    for (int t = t0; t < t1; ++t) {
        const device T* Ab = A + ((long)ea[t] * C_ + c) * B_ * B_;
        const device T* Bb = Bm + ((long)eb[t] * C_ + c) * B_ * B_;
        for (int k0 = 0; k0 < B_; k0 += 8) {
            simdgroup_load(a0, Ab + (16 * ti) * B_ + k0, B_);
            simdgroup_load(a1, Ab + (16 * ti + 8) * B_ + k0, B_);
            simdgroup_load(b0, Bb + (16 * tj) * B_ + k0, B_, ulong2(0, 0), true);
            simdgroup_load(b1, Bb + (16 * tj + 8) * B_ + k0, B_, ulong2(0, 0), true);
            simdgroup_multiply_accumulate(acc00, a0, b0, acc00);
            simdgroup_multiply_accumulate(acc01, a0, b1, acc01);
            simdgroup_multiply_accumulate(acc10, a1, b0, acc10);
            simdgroup_multiply_accumulate(acc11, a1, b1, acc11);
        }
    }
    }
    if (HAS_FAR) {
        // far operands in U (fp32): M2t carries the y-core scale, which overflows fp16
        const device U* Mb = M2t + ((long)e * C_ + c) * B_ * RP;   // [b, RP]
        const device U* Nb = M3 + ((long)e * C_ + c) * RP * B_;    // [RP, b]
        const device U* Qu = Q + (long)nu[e] * B_ * RP;            // [b, RP]
        const device U* Qv = Q + (long)nv[e] * B_ * RP;
        MAT2 a0, a1, b0, b1;
        for (int k0 = 0; k0 < RP; k0 += 8) {
            // M2t Q_v^T
            simdgroup_load(a0, Mb + (16 * ti) * RP + k0, RP);
            simdgroup_load(a1, Mb + (16 * ti + 8) * RP + k0, RP);
            simdgroup_load(b0, Qv + (16 * tj) * RP + k0, RP, ulong2(0, 0), true);
            simdgroup_load(b1, Qv + (16 * tj + 8) * RP + k0, RP, ulong2(0, 0), true);
            simdgroup_multiply_accumulate(acc00, a0, b0, acc00);
            simdgroup_multiply_accumulate(acc01, a0, b1, acc01);
            simdgroup_multiply_accumulate(acc10, a1, b0, acc10);
            simdgroup_multiply_accumulate(acc11, a1, b1, acc11);
            // Q_u M3
            simdgroup_load(a0, Qu + (16 * ti) * RP + k0, RP);
            simdgroup_load(a1, Qu + (16 * ti + 8) * RP + k0, RP);
            simdgroup_load(b0, Nb + k0 * B_ + 16 * tj, B_);
            simdgroup_load(b1, Nb + k0 * B_ + 16 * tj + 8, B_);
            simdgroup_multiply_accumulate(acc00, a0, b0, acc00);
            simdgroup_multiply_accumulate(acc01, a0, b1, acc01);
            simdgroup_multiply_accumulate(acc10, a1, b0, acc10);
            simdgroup_multiply_accumulate(acc11, a1, b1, acc11);
        }
    }
    threadgroup float* S = stg + sg * 256;
    simdgroup_store(acc00, S, 16);
    simdgroup_store(acc01, S + 8, 16);
    simdgroup_store(acc10, S + 128, 16);
    simdgroup_store(acc11, S + 136, 16);
    threadgroup_barrier(mem_flags::mem_threadgroup);
    int nthr = 32 * NT * NT;
    for (int q = tid; q < B_ * B_; q += nthr) {
        int i = q / B_;
        int j = q % B_;
        int s = (i / 16) * NT + (j / 16);
        float v = stg[s * 256 + (i % 16) * 16 + (j % 16)];
        out[(((long)e * B_ + i) * B_ + j) * C_ + c] = (OT)v;
    }
"""

_BUILD = """
    // grid: (M r, M r, cw) -> one output element; 32-bit index math
    uint col = thread_position_in_grid.x;
    uint row = thread_position_in_grid.y;
    uint c = thread_position_in_grid.z;
    uint Cw = dims[0];
    uint M_ = dims[1];
    uint R_ = dims[2];
    uint MR = M_ * R_;
    if (col >= MR || row >= MR) return;
    uint u = row / R_, i = row - u * R_;
    uint k = col / R_, j = col - k * R_;
    int f = fmap[u * M_ + k];
    OT v = (OT)0;
    if (f >= 0) {
        v = (OT)core[((f * Cw + c) * R_ + i) * R_ + j];
    } else if (HAS_NEAR) {
        int e = nmap[u * M_ + k];
        if (e >= 0) v = (OT)near[((e * Cw + c) * R_ + i) * R_ + j];
    }
    out[((ulong)c * MR + row) * MR + col] = v;
"""

_EXTRACT = """
    // grid: (r * r, cw, P) -> one output element
    uint ij = thread_position_in_grid.x;
    uint c = thread_position_in_grid.y;
    uint p = thread_position_in_grid.z;
    uint Cw = dims[0];
    uint M_ = dims[1];
    uint R_ = dims[2];
    uint MR = M_ * R_;
    if (ij >= R_ * R_) return;
    uint i = ij / R_, j = ij - i * R_;
    uint u = pu[p], v = pv[p];
    out[((ulong)p * Cw + c) * R_ * R_ + ij] = (OT)Z[((ulong)c * MR + u * R_ + i) * MR + v * R_ + j];
"""

_K = {}
_DIMS = {}


def _dims(*vals):
    """Kernel shape constants, uploaded once per distinct shape (no host upload in the hot path)."""
    if vals not in _DIMS:
        _DIMS[vals] = mx.array(list(vals), dtype=mx.int32)
        mx.eval(_DIMS[vals])
    return _DIMS[vals]


def _mat(dt):
    return {mx.float16: "simdgroup_half8x8", mx.bfloat16: "simdgroup_bfloat8x8"}.get(dt, "simdgroup_float8x8")


def fused_near(An, Bn, M2t, M3, Qp, tables, out_dtype=None, far_dtype=mx.float32):
    """An, Bn [E, cw, b, b] (fp16 or fp32); M2t [E, cw, b, rp], M3 [E, cw, rp, b], Qp [M, b, rp] (rp % 8 == 0)
    in ``far_dtype`` (fp32 by default: these carry the far-core scale). M2t = None skips the far terms.
    Returns [E, b, b, cw] in ``out_dtype``."""
    E, C, b, _ = An.shape
    assert b % 16 == 0 and b <= 64
    dt = An.dtype
    out_dtype = out_dtype or dt
    has_far = M2t is not None
    rp = Qp.shape[-1] if has_far else 8
    key = ("fused", str(dt), str(far_dtype))
    if key not in _K:
        _K[key] = mx.fast.metal_kernel(
            name=f"v5_fused_near_{str(dt).split('.')[-1]}_{str(far_dtype).split('.')[-1]}",
            input_names=["A", "Bm", "M2t", "M3", "Q", "ptr", "ea", "eb", "nu", "nv", "dims"], output_names=["out"],
            source=_FUSED.replace("MAT2", _mat(far_dtype)).replace("MAT", _mat(dt)), header=_HDR)
    if not has_far:
        z = mx.zeros((256,), dtype=far_dtype)  # dummy (a 1-element input would be bound as a constant)
        M2t = M3 = Qp = z
    nsg = (b // 16) ** 2
    return _K[key](inputs=[An, Bn.astype(dt), M2t.astype(far_dtype), M3.astype(far_dtype), Qp.astype(far_dtype),
                           tables.t1_ptr, tables.t1_ea, tables.t1_eb, tables.near_u, tables.near_v,
                           _dims(C)],
                   template=[("T", dt), ("U", far_dtype), ("OT", out_dtype), ("BS", b), ("RP", rp), ("HAS_FAR", has_far)],
                   grid=(E * C * 32 * nsg, 1, 1), threadgroup=(32 * nsg, 1, 1),
                   output_shapes=[(E, b, b, C)], output_dtypes=[out_dtype])[0]


def build_gl(core, near, tables, out_dtype=mx.float32):
    """core [F, cw, r, r] (compact far list), near [E, cw, r, r] or None -> [cw, M r, M r]."""
    F, cw, r, _ = core.shape
    M = tables.M
    has_near = near is not None
    key = ("build", str(core.dtype), str(out_dtype))
    if key not in _K:
        _K[key] = mx.fast.metal_kernel(name="v5_build_gl", input_names=["core", "near", "fmap", "nmap", "dims"],
                                       output_names=["out"], source=_BUILD)
    if not has_near:
        near = mx.zeros((256,), dtype=core.dtype)
    MR = M * r
    return _K[key](inputs=[core, near.astype(core.dtype), tables.fmap, tables.nmap, _dims(cw, M, r)],
                   template=[("OT", out_dtype), ("HAS_NEAR", has_near)], grid=(MR, MR, cw), threadgroup=(min(MR, 256), 1, 1),
                   output_shapes=[(cw, M * r, M * r)], output_dtypes=[out_dtype])[0]


def extract(Z, pu, pv, r, out_dtype=mx.float32):
    """Z [cw, M r, M r] -> blocks [P, cw, r, r] at pairs (pu[p], pv[p])."""
    cw, MR, _ = Z.shape
    M = MR // r
    P = pu.shape[0]
    key = ("extract", str(Z.dtype), str(out_dtype))
    if key not in _K:
        _K[key] = mx.fast.metal_kernel(name="v5_extract", input_names=["Z", "pu", "pv", "dims"], output_names=["out"],
                                       source=_EXTRACT)
    return _K[key](inputs=[Z, pu, pv, _dims(cw, M, r, P)], template=[("OT", out_dtype)],
                   grid=(r * r, cw, max(P, 1)), threadgroup=(min(r * r, 256), 1, 1), output_shapes=[(P, cw, r, r)],
                   output_dtypes=[out_dtype])[0]
