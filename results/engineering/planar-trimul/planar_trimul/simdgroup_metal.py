"""Near x near term with Apple simdgroup matrix instructions (``<metal_simdgroup_matrix>``).

Y[e, c] = sum_t A[ea_t, c] B[eb_t, c]^T over the CSR triple list of v2's near kernel. One threadgroup
per (output block, channel); (b / 16)^2 simdgroups, each owning a 16 x 16 output sub-tile as 2 x 2
``simdgroup_float8x8`` accumulators. For every triple and every 8-wide K slice a simdgroup loads two
8 x 8 tiles of A and two transposed 8 x 8 tiles of B straight from device memory
(``simdgroup_load`` with ``transpose_matrix``) and issues four ``simdgroup_multiply_accumulate``.
Inputs may be fp16 (``simdgroup_half8x8`` operands, fp32 accumulation) or fp32. b must be a multiple
of 16 and at most 64.
"""
from __future__ import annotations

try:
    import mlx.core as mx
except ImportError:  # pragma: no cover
    mx = None

from .metal_kernels import near_csr

_HEADER = "#include <metal_simdgroup_matrix>\nusing namespace metal;\n"

_SRC = """
    const int B_ = BS;
    const int NT = BS / 16;
    uint sg = simdgroup_index_in_threadgroup;
    uint ec = threadgroup_position_in_grid.x;
    int C_ = dims[0];
    int e = ec / C_;
    int c = ec % C_;
    int ti = sg / NT;
    int tj = sg % NT;
    simdgroup_float8x8 acc00 = make_filled_simdgroup_matrix<float, 8, 8>(0.0f);
    simdgroup_float8x8 acc01 = make_filled_simdgroup_matrix<float, 8, 8>(0.0f);
    simdgroup_float8x8 acc10 = make_filled_simdgroup_matrix<float, 8, 8>(0.0f);
    simdgroup_float8x8 acc11 = make_filled_simdgroup_matrix<float, 8, 8>(0.0f);
    int t0 = offsets[e];
    int t1 = offsets[e + 1];
    for (int t = t0; t < t1; ++t) {
        const device T* Ab = A + ((long)ea[t] * C_ + c) * B_ * B_;
        const device T* Bb = Bm + ((long)eb[t] * C_ + c) * B_ * B_;
        for (int k0 = 0; k0 < B_; k0 += 8) {
            MAT a0, a1, b0, b1;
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
    device float* O = out + ((long)e * C_ + c) * B_ * B_;
    simdgroup_store(acc00, O + (16 * ti) * B_ + 16 * tj, B_);
    simdgroup_store(acc01, O + (16 * ti) * B_ + 16 * tj + 8, B_);
    simdgroup_store(acc10, O + (16 * ti + 8) * B_ + 16 * tj, B_);
    simdgroup_store(acc11, O + (16 * ti + 8) * B_ + 16 * tj + 8, B_);
"""

_K = {}


def _kernel(dtype):
    key = str(dtype)
    if key not in _K:
        mat = "simdgroup_half8x8" if dtype == mx.float16 else "simdgroup_float8x8"
        _K[key] = mx.fast.metal_kernel(name=f"simd_near_{'h' if dtype == mx.float16 else 'f'}",
                                       input_names=["A", "Bm", "offsets", "ea", "eb", "dims"], output_names=["out"],
                                       source=_SRC.replace("MAT", mat), header=_HEADER)
    return _K[key]


def simd_near_trimul(An, Bn, st):
    """An, Bn: [E, C, b, b] (fp16 or fp32). Returns fp32 [E, C, b, b]."""
    E, C, b, _ = An.shape
    if b % 16 or b > 64 or An.dtype not in (mx.float16, mx.float32):
        from .metal_kernels import sparse_near_trimul
        return sparse_near_trimul(An, Bn, st).astype(mx.float32)
    offs, ea, eb = near_csr(st)
    nsg = (b // 16) ** 2
    k = _kernel(An.dtype)
    return k(inputs=[An, Bn.astype(An.dtype), offs, ea, eb, mx.array([C], dtype=mx.int32)],
             template=[("T", An.dtype), ("BS", b)], grid=(E * C * 32 * nsg, 1, 1), threadgroup=(32 * nsg, 1, 1),
             output_shapes=[An.shape], output_dtypes=[mx.float32])[0]
