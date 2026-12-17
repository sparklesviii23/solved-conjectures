"""v5 tests: GPU-resident tables, fused Metal kernels, the stall-free engine, factored cores."""
import numpy as np
import pytest
import torch

mx = pytest.importorskip("mlx.core")

from planar_trimul import build_layout, leaf_plan  # noqa: E402
from planar_trimul.layer import TriangleStack  # noqa: E402
from planar_trimul.metal_kernels import sparse_near_trimul_reference  # noqa: E402
from planar_trimul.persistent_h2 import BlockParams, Structure  # noqa: E402
from planar_trimul.v4_engine import V4Engine  # noqa: E402
from planar_trimul.v5_csr import CSRTables  # noqa: E402
from planar_trimul.v5_engine import AlpertV5, FactoredCore, V5Engine, factor_cores  # noqa: E402
from planar_trimul.v5_metal import build_gl, extract, fused_near  # noqa: E402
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
    out = eng.decompress(z).astype(mx.float32)
    assert bool(mx.all(mx.isfinite(out)))
    return np.array(out), eng


def _rel(out, ref, R):
    return np.linalg.norm(out[R] - ref[R]) / np.linalg.norm(ref[R])


def _tables(n=1024, b=64):
    g = family_a(n, 0)
    lay = build_layout(g, "dual_tree", b=b)
    far = leaf_plan(g, lay, 1.0).far.numpy()
    return far, CSRTables(far), Structure(far, b, np.ones((lay.m, b))), lay.m


# ----------------------------------------------------------------------------- kernels
@pytest.mark.parametrize("b", [32, 64])
@pytest.mark.parametrize("r", [12, 16, "b"])
def test_fused_near_parity(b, r):
    far, T, st, M = _tables(1024 if b == 64 else 512, b)
    r = b if r == "b" else r
    rp = -(-r // 8) * 8
    rng = np.random.default_rng(0)
    E, C = T.E, 4
    A = mx.array(rng.standard_normal((E, C, b, b)).astype(np.float32))
    B = mx.array(rng.standard_normal((E, C, b, b)).astype(np.float32))
    M2 = mx.array(rng.standard_normal((E, C, b, rp)).astype(np.float32))
    M3 = mx.array(rng.standard_normal((E, C, rp, b)).astype(np.float32))
    Q = mx.array(rng.standard_normal((M, b, rp)).astype(np.float32))
    ref = (sparse_near_trimul_reference(A, B, st) + M2 @ Q[T.near_v][:, None].swapaxes(-1, -2)
           + Q[T.near_u][:, None] @ M3)
    for dt, tol in ((mx.float32, 5e-5), (mx.float16, 1e-3)):
        out = fused_near(A.astype(dt), B.astype(dt), M2, M3, Q, T, out_dtype=mx.float32).transpose(0, 3, 1, 2)
        assert float(mx.abs(out - ref).max() / mx.abs(ref).max()) < tol


def test_build_gl_and_extract_exact():
    far, T, st, M = _tables()
    rng = np.random.default_rng(1)
    r, C = 12, 4
    core = mx.array(rng.standard_normal((T.F, C, r, r)).astype(np.float32))
    RA = mx.array(rng.standard_normal((T.E, C, r, r)).astype(np.float32))
    d = mx.zeros((M * M, C, r, r)).at[mx.array(np.flatnonzero(far.reshape(-1)).astype(np.int32))].add(core)
    d = d.at[mx.array(np.flatnonzero(~far.reshape(-1)).astype(np.int32))].add(RA)
    ref = d.reshape(M, M, C, r, r).transpose(2, 0, 3, 1, 4).reshape(C, M * r, M * r)
    gl = build_gl(core, RA, T)
    assert float(mx.abs(gl - ref).max()) == 0.0
    assert float(mx.abs(extract(gl, T.far_u, T.far_v, r) - core).max()) == 0.0
    assert float(mx.abs(extract(gl, T.near_u, T.near_v, r) - RA).max()) == 0.0


def test_contraction_matches_v4_and_uploads_nothing():
    lay, plan, stack, zp, ref, R = _setup("A", n=512, C=8, depth=1)
    e4 = V4Engine(lay, plan.far.numpy(), rank=12, p=12, groups=1)
    e5 = V5Engine(lay, plan.far.numpy(), rank=12, p=12, groups=1)
    rng = np.random.default_rng(3)
    E, F, b, M, cw = e5.T.E, e5.T.F, e5.b, e5.m, 8
    an = mx.array(rng.standard_normal((E, b, b, cw)).astype(np.float32))
    bn = mx.array(rng.standard_normal((E, b, b, cw)).astype(np.float32))
    ca = mx.array(rng.standard_normal((F, cw, 12, 12)).astype(np.float32))
    cb = mx.array(rng.standard_normal((F, cw, 12, 12)).astype(np.float32))
    Q = mx.array(np.linalg.qr(rng.standard_normal((M, b, 12)))[0].astype(np.float32))
    yn4, yc4 = e4.contract_group_chunk(an, bn, ca, cb, Q)
    An, Bn = an.transpose(0, 3, 1, 2), bn.transpose(0, 3, 1, 2)
    mx.eval(*e5.contract_group_chunk(An, Bn, ca, cb, Q))  # first call: kernel build, shape constants
    real_array = mx.array
    mx.array = lambda *a, **k: (_ for _ in ()).throw(AssertionError("host upload in the hot path"))
    try:
        yn5, yc5 = e5.contract_group_chunk(An, Bn, ca, cb, Q)
        mx.eval(yn5, yc5)
    finally:
        mx.array = real_array
    assert float(mx.abs(yn5 - yn4).max() / mx.abs(yn4).max()) < 5e-5
    assert float(mx.abs(yc5 - yc4).max() / mx.abs(yc4).max()) < 5e-5


# ----------------------------------------------------------------------------- engine exactness and drift
@pytest.mark.parametrize("fam", ["A", "B", "C"])
@pytest.mark.parametrize("depth", [1, 2])  # outgoing; outgoing + incoming
def test_v5_exact_at_full_rank_fp32(fam, depth):
    lay, plan, stack, zp, ref, R = _setup(fam, depth=depth)
    out, eng = _run(V5Engine, lay, plan, stack, zp, 32, 32, groups=1)
    assert eng.n_far > 0 and _rel(out, ref, R) < 1e-4


def test_v5_exact_at_full_rank_fp16():
    lay, plan, stack, zp, ref, R = _setup("B")
    out, _ = _run(V5Engine, lay, plan, stack, zp, 32, 32, dtype=mx.float16, groups=1)
    assert _rel(out, ref, R) < 5e-3


def test_v5_48_block_exact_and_streaming_skeleton():
    lay, plan, stack, zp, ref, R = _setup("A", n=256, C=32, depth=48)
    out, _ = _run(V5Engine, lay, plan, stack, zp, 32, 32, groups=4, skel_once_mb=0)
    assert _rel(out, ref, R) < 1e-4


def test_v5_drift_matches_v4():
    lay, plan, stack, zp, ref, R = _setup("A", n=512, C=32, depth=4)
    o4, _ = _run(V4Engine, lay, plan, stack, zp, 12, 12, groups=1)
    o5, _ = _run(V5Engine, lay, plan, stack, zp, 12, 12, groups=1)
    d4, d5 = _rel(o4, ref, R), _rel(o5, ref, R)
    assert abs(d5 - d4) < 0.01 * d4


# ----------------------------------------------------------------------------- factored cores, v5B
def test_factor_cores_rank_k_optimal():
    rng = np.random.default_rng(4)
    X = rng.standard_normal((50, 3, 16, 4)) @ rng.standard_normal((50, 3, 4, 16))
    X = X + 1e-3 * rng.standard_normal(X.shape)
    f = factor_cores(mx.array(X.astype(np.float32)), 4)
    assert isinstance(f, FactoredCore)
    err = np.linalg.norm(np.array(f.full()) - X) / np.linalg.norm(X)
    s = np.linalg.svd(X, compute_uv=False)
    best = np.sqrt((s[..., 4:] ** 2).sum() / (s ** 2).sum())
    assert err < 1.05 * best + 1e-6


def test_v5_core_rank_full_is_exact():
    lay, plan, stack, zp, ref, R = _setup("C")
    out, _ = _run(V5Engine, lay, plan, stack, zp, 32, 32, groups=1, core_rank=32)
    assert _rel(out, ref, R) < 1e-4


def test_v5b_complete_basis_equals_dense():
    lay, plan, stack, zp, ref, R = _setup("A")
    out, _ = _run(AlpertV5, lay, plan, stack, zp, 32, 32, groups=1)
    assert _rel(out, ref, R) < 1e-4


def test_factor_cores_tiny_and_zero_blocks():
    """Cores of 1e-25 scale or exactly zero (padded clusters) must not blow up the factors."""
    rng = np.random.default_rng(5)
    X = rng.standard_normal((6, 2, 12, 12)).astype(np.float32)
    X[1] *= 1e-25
    X[2] = 0.0
    f = factor_cores(mx.array(X), 4)
    assert float(mx.abs(f.U).max()) <= 1.0 + 1e-5
    rec = np.array(f.full())
    assert np.isfinite(rec).all()
    assert np.abs(rec[2]).max() == 0.0
    s = np.linalg.svd(X.astype(np.float64), compute_uv=False)
    for i in (0, 1):
        best = np.sqrt((s[i][..., 4:] ** 2).sum() / (s[i] ** 2).sum())
        d, x = (rec[i] - X[i]).astype(np.float64) * 1e25, X[i].astype(np.float64) * 1e25
        assert np.linalg.norm(d) / np.linalg.norm(x) < 1.3 * best
