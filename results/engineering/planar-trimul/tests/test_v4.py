"""v4 tests: exact engine, simdgroup kernel, quantized near store, QTT exactness, Alpert bases and block."""
import numpy as np
import pytest
import torch

mx = pytest.importorskip("mlx.core")

from planar_trimul import build_layout, leaf_plan  # noqa: E402
from planar_trimul.alpert_native import AlpertNative, gauss_rows, legendre_basis  # noqa: E402
from planar_trimul.layer import TriangleStack  # noqa: E402
from planar_trimul.near_compress import NearStore, QuantNear, hadamard  # noqa: E402
from planar_trimul.persistent_h2 import BlockParams, Structure  # noqa: E402
from planar_trimul.qtt_trimul import max_bond, qtt_trimul, tt_dense, tt_svd  # noqa: E402
from planar_trimul.simdgroup_metal import simd_near_trimul  # noqa: E402
from planar_trimul.v4_engine import V4Engine  # noqa: E402
from planar_trimul import metal_kernels  # noqa: E402
from graph_families import PairGenerator, family_a, family_b, family_c_delaunay  # noqa: E402

FAMS = {"A": (family_a, "dual_tree"), "B": (lambda n, s: family_b(n, s, 1), "dual_tree"),
        "C": (family_c_delaunay, "planar_2d_spectral")}


def _setup(fam, n=256, C=16, depth=2, b=32):
    make, order = FAMS[fam]
    g = make(n, 0)
    lay = build_layout(g, order, b=b)
    plan = leaf_plan(g, lay, 1.0)
    gen = PairGenerator(g, seed=4, noise=1e-3)
    z0 = torch.stack([gen.channel(0, i) for i in range(C)], -1)
    z0 = z0 / z0.std()
    stack = TriangleStack(depth, C, C, seed=0)
    zp, mask = TriangleStack.to_leaf_order(z0, lay)
    with torch.no_grad():
        ref = stack(zp, mask).numpy()
    real = lay.perm < lay.n
    return lay, plan, stack, zp, ref, np.ix_(real, real)


def _run(cls, lay, plan, stack, zp, r, p, dtype=None, **kw):
    eng = cls(lay, plan.far.numpy(), rank=r, p=p, dtype=dtype, **kw)
    params = [BlockParams.from_torch(blk, dtype) for blk in stack.blocks]
    z = eng.run(eng.compress_dense(zp.numpy()), params)
    return np.array(eng.decompress(z).astype(mx.float32)), eng


def _rel(out, ref, R):
    return np.linalg.norm(out[R] - ref[R]) / np.linalg.norm(ref[R])


# ----------------------------------------------------------------------------- v4A exactness
@pytest.mark.parametrize("fam", ["A", "B", "C"])
@pytest.mark.parametrize("kernel", ["simdgroup", "metal"])
def test_v4a_exact_at_full_rank_fp32(fam, kernel):
    lay, plan, stack, zp, ref, R = _setup(fam)
    out, eng = _run(V4Engine, lay, plan, stack, zp, 32, 32, groups=1, near_kernel=kernel)
    assert eng.n_far > 0
    assert _rel(out, ref, R) < 1e-4


def test_v4a_exact_at_full_rank_fp16():
    lay, plan, stack, zp, ref, R = _setup("A")
    out, _ = _run(V4Engine, lay, plan, stack, zp, 32, 32, dtype=mx.float16, groups=1)
    assert np.isfinite(out).all()
    assert _rel(out, ref, R) < 5e-3


def test_v4a_rank_schedule_exact_early_then_compressed():
    lay, plan, stack, zp, ref, R = _setup("A", n=512, C=32, depth=4)
    out, eng = _run(V4Engine, lay, plan, stack, zp, 32, 32, groups=4,
                    rank_schedule=lambda l: (32, 32) if l < 2 else (16, 24))
    assert eng.r == 16 and np.isfinite(out).all()
    assert _rel(out, ref, R) < 0.05


# ----------------------------------------------------------------------------- Bridge 5: kernel and storage
def test_simdgroup_near_kernel_parity():
    g = family_a(1024, 0)
    lay = build_layout(g, "dual_tree", b=64)
    st = Structure(leaf_plan(g, lay, 1.0).far.numpy(), 64, np.ones((lay.m, 64)))
    rng = np.random.default_rng(0)
    A = mx.array(rng.standard_normal((st.n_near, 4, 64, 64)).astype(np.float32))
    B = mx.array(rng.standard_normal((st.n_near, 4, 64, 64)).astype(np.float32))
    ref = metal_kernels.sparse_near_trimul_reference(A, B, st)
    for dt, tol in ((mx.float32, 1e-5), (mx.float16, 1e-3)):
        out = simd_near_trimul(A.astype(dt), B.astype(dt), st)
        assert out.dtype == mx.float32
        assert float(mx.abs(out - ref).max() / mx.abs(ref).max()) < tol


def test_hadamard_orthogonal():
    for C in (16, 128):
        H = np.array(hadamard(C))
        assert np.abs(H @ H.T - np.eye(C)).max() < 1e-5


@pytest.mark.parametrize("rotate", [False, True])
def test_quantized_near_store_error(rotate):
    rng = np.random.default_rng(1)
    near = mx.array(rng.standard_normal((12, 32, 32, 128)).astype(np.float32))
    for bits, tol in ((8, 1e-2), (4, 0.2)):
        q = QuantNear(near, bits, rotate=rotate)
        back = q.get(slice(0, 12)).astype(mx.float32)
        err = float(mx.linalg.norm((back - near).reshape(-1)) / mx.linalg.norm(near.reshape(-1)))
        assert err < tol, (bits, err)
        assert q.nbytes < near.nbytes * (bits / 32 + 0.1)
    s = NearStore.from_array(near, rows=4, bits=16)
    assert len(s.chunks) == 3
    assert float(mx.abs(s.full() - near).max()) == 0.0


# ----------------------------------------------------------------------------- v4B QTT
@pytest.mark.parametrize("n", [32, 64, 128])
def test_qtt_mpo_product_exact(n):
    rng = np.random.default_rng(n)
    A = rng.standard_normal((n, n)).astype(np.float32)
    B = rng.standard_normal((n, n)).astype(np.float32)
    ca, cb = tt_svd(A, eps=1e-9), tt_svd(B, eps=1e-9)
    assert np.abs(tt_dense(ca) - A).max() < 1e-4
    Y = qtt_trimul(ca, cb, eps=1e-9)
    Yd = A.astype(np.float64) @ B.T.astype(np.float64)
    assert np.linalg.norm(tt_dense(Y) - Yd) / np.linalg.norm(Yd) < 1e-5


def test_qtt_smooth_kernel_low_bond():
    x = np.arange(1024)
    K = np.exp(-np.abs(x[:, None] - x[None, :]) / 20.0)
    c = tt_svd(K, eps=1e-4)
    assert max_bond(c) <= 8
    assert np.linalg.norm(tt_dense(c) - K) / np.linalg.norm(K) < 1e-4


# ----------------------------------------------------------------------------- v4C Alpert
@pytest.mark.parametrize("b,r", [(32, 8), (64, 16), (64, 24)])
def test_alpert_basis_orthonormal_and_wellposed(b, r):
    Q = legendre_basis(b, r)
    assert np.abs(Q.T @ Q - np.eye(r)).max() < 1e-13
    rows = gauss_rows(b, r)
    assert len(set(rows.tolist())) == r
    assert np.linalg.cond(Q[rows]) < 10


def test_alpert_native_complete_basis_equals_dense():
    lay, plan, stack, zp, ref, R = _setup("A")
    out, _ = _run(AlpertNative, lay, plan, stack, zp, 32, 32, groups=1)
    assert _rel(out, ref, R) < 1e-4


def test_alpert_native_finite_low_rank():
    lay, plan, stack, zp, ref, R = _setup("C", n=512, C=32, depth=4)
    out, _ = _run(AlpertNative, lay, plan, stack, zp, 8, 8, groups=1, dtype=mx.float16)
    assert np.isfinite(out).all()


# ----------------------------------------------------------------------------- Bridge 4
def test_bcr_level_split_equals_flat_gemm():
    from planar_trimul.bcr_htree_engine import adaptive_ranks, far_far_flat, far_far_levels
    rng = np.random.default_rng(2)
    M, r = 16, 6
    mask = rng.random((M, M)) < 0.6
    Sa = rng.standard_normal((M, M, r, r)) * mask[..., None, None]
    Sb = rng.standard_normal((M, M, r, r)) * mask[..., None, None]
    Y, fl = far_far_levels(Sa, Sb, np.arange(M) % 4)
    assert np.abs(Y - far_far_flat(Sa, Sb)).max() < 1e-10 and len(fl) == 4
    core = rng.standard_normal((5, 3, 8, 3)) @ rng.standard_normal((5, 3, 3, 8))  # rank 3 blocks
    out = adaptive_ranks(core, 1e-8)
    assert out["max_rank"] == 3 and out["rel_err"] < 1e-8
