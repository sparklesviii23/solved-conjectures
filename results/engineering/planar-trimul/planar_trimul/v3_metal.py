"""Metal kernels used by v3.

v3 reuses the register-blocked near-field kernel of v2 (``sparse_near_trimul``: CSR triple list,
4 x 4 register patches, fp32 accumulation; 2.3-4.6x faster than the MLX gather path).

A fused skeleton kernel (restrict Q_sub S Q_sub^T -> LayerNorm -> gates -> lift P X P^T in threadgroup
memory) was considered and not written. Measured at N = 2048 / 4096 (fp16, r = 8, p = 16), the
skeleton restriction costs 5.6 / 22.5 ms out of a 396 / 1146 ms block (1.4 / 2.0%), and the entrywise
maps on the skeleton are GEMM-shaped (p^2 F rows x C columns). The block time is dominated by the
per-group compressed contraction, so the fused kernel could not change the result. Following the
v2 rule (a custom kernel is enabled only when it beats compiled MLX), none is added here.
"""
from __future__ import annotations

from .metal_kernels import near_csr, sparse_near_trimul, sparse_near_trimul_reference  # noqa: F401

SKELETON_SHARE = {"N=2048": (5.6, 396.0), "N=4096": (22.5, 1146.0)}  # (restrict ms, block ms), measured
