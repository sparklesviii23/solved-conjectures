"""v3 tests: QDEIM skeleton, cross-fiber bases, grouped state, exactness, memory, storage."""
import numpy as np
import pytest
import torch

mx = pytest.importorskip("mlx.core")

from planar_trimul import build_layout, leaf_plan  # noqa: E402
from planar_trimul.dlra_bug import basis_from_gram, basis_from_gram_rr, orth_error  # noqa: E402
from planar_trimul.grouped_h2 import lift, restrict  # noqa: E402
from planar_trimul.grouped_htree import build_htree  # noqa: E402
from planar_trimul.layer import TriangleStack  # noqa: E402
from planar_trimul.persistent_h2 import BlockParams  # noqa: E402
from planar_trimul.qdeim import build_skeleton  # noqa: E402
from planar_trimul.v3_engine import V3Engine  # noqa: E402
from planar_trimul import v3_metal  # noqa: E402
from graph_families import PairGenerator, family_a, family_b, family_c_delaunay  # noqa: E402

FAMS = {"A": (family_a, "dual_tree"), "B": (lambda n, s: family_b(n, s, 1), "dual_tree"),
        "C": (family_c_delaunay, "planar_2d_spectral")}


def _orthonormal(G, M, b, r, seed=0):
    rng = np.random.default_rng(seed)
    return np.linalg.qr(rng.standard_normal((G, M, b, r)))[0].astype(np.float32)


# ----------------------------------------------------------------------------- QDEIM
def test_qdeim_identity_and_padding():
    G, M, b, r = 4, 6, 32, 8
    Q = _orthonormal(G, M, b, r)
    real = np.ones((M, b))
    real[-1, 20:] = 0  # padding rows in the last leaf
    Q[:, -1, 20:] = 0
    Q[:, -1] = np.linalg.qr(Q[:, -1])[0] * real[-1][None, :, None]
    sk = build_skeleton(Q, real, p=12)
    assert np.all(real[np.arange(M)[:, None], sk.pivots] > 0)  # no padded pivot
    PE = np.einsum("gmrp,gmpq->gmrq", sk.P, sk.E)
    assert np.abs(PE - np.eye(r)).max() < 1e-4


def test_qdeim_full_rank_is_exact():
    G, M, b = 2, 3, 16
    Q = np.broadcast_to(np.eye(b, dtype=np.float32), (G, M, b, b)).copy()
    sk = build_skeleton(Q, np.ones((M, b)), p=b)
    assert sk.pivots.shape[1] == b
    assert np.abs(np.einsum("gmrp,gmpq->gmrq", sk.P, sk.E) - np.eye(b)).max() < 1e-6


def test_qdeim_kappa_guard():
    G, M, b, r = 2, 4, 32, 8
    Q = _orthonormal(G, M, b, r, seed=3)
    sk = build_skeleton(Q, np.ones((M, b)), p=r, kappa_max=3.0)
    assert np.all(sk.kappa <= 3.0 + 1e-6) or sk.pivots.shape[1] == b
    assert sk.pivots.shape[1] >= r


def test_skeleton_lift_reproduces_span():
    """P X_skel P^T recovers the core whenever the block lies in span(Q) x span(Q) (Theorem 1)."""
    G, M, b, r, C, F = 2, 4, 32, 6, 8, 5
    Q = _orthonormal(G, M, b, r, seed=1)
    sk = build_skeleton(Q, np.ones((M, b)), p=10)
    rng = np.random.default_rng(2)
    S = rng.standard_normal((F, C, r, r)).astype(np.float32)
    u, v = rng.integers(0, M, F), rng.integers(0, M, F)
    R = np.take_along_axis(Q, sk.pivots[None, :, :, None].repeat(G, 0).repeat(r, 3), axis=2)
    Xs = restrict(mx.array(S), mx.array(R[:, u]), mx.array(R[:, v]))
    S2 = lift(Xs, mx.array(sk.P[:, u]), mx.array(sk.P[:, v]))
    assert np.abs(np.array(S2) - S).max() < 1e-4


# ----------------------------------------------------------------------------- bases
def test_bug_bases_orthonormal():
    rng = np.random.default_rng(0)
    G, M, b = 4, 8, 64
    X = rng.standard_normal((G, M, b, 100)).astype(np.float32)
    gram = X @ np.swapaxes(X, -1, -2)
    real = np.ones((M, b))
    assert orth_error(basis_from_gram(gram, real, 16), real) < 1e-5
    assert orth_error(basis_from_gram_rr(mx.array(gram), real, 16), real) < 1e-5


# ----------------------------------------------------------------------------- exactness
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


def _run_v3(lay, plan, stack, zp, r, p, G=8, dtype=None, **kw):
    eng = V3Engine(lay, plan.far.numpy(), rank=r, p=p, groups=G, dtype=dtype, **kw)
    params = [BlockParams.from_torch(blk, dtype) for blk in stack.blocks]
    z = eng.run(eng.compress_dense(zp.numpy()), params)
    return np.array(eng.decompress(z).astype(mx.float32)), eng


@pytest.mark.parametrize("fam", ["A", "B", "C"])
@pytest.mark.parametrize("depth", [1, 2])  # depth 1: outgoing only; depth 2: outgoing + incoming
def test_v3_exact_at_full_rank_fp32(fam, depth):
    lay, plan, stack, zp, ref, R = _setup(fam, depth=depth)
    out, eng = _run_v3(lay, plan, stack, zp, r=32, p=32)
    assert eng.n_far > 0
    assert np.linalg.norm(out[R] - ref[R]) / np.linalg.norm(ref[R]) < 1e-4


def test_v3_exact_at_full_rank_fp16():
    lay, plan, stack, zp, ref, R = _setup("A", depth=2)
    out, _ = _run_v3(lay, plan, stack, zp, r=32, p=32, dtype=mx.float16)
    assert np.linalg.norm(out[R] - ref[R]) / np.linalg.norm(ref[R]) < 5e-3


def test_v3_48_block_exact_at_full_rank():
    lay, plan, stack, zp, ref, R = _setup("A", n=256, C=32, depth=48)
    out, _ = _run_v3(lay, plan, stack, zp, r=32, p=32)
    assert np.linalg.norm(out[R] - ref[R]) / np.linalg.norm(ref[R]) < 1e-4


def test_v3_accurate_point_drift():
    lay, plan, stack, zp, ref, R = _setup("A", n=512, C=128, depth=48)
    out, _ = _run_v3(lay, plan, stack, zp, r=16, p=24)
    assert np.linalg.norm(out[R] - ref[R]) / np.linalg.norm(ref[R]) < 0.02


# ----------------------------------------------------------------------------- memory, kernels, storage
def test_v3_peak_memory_4096_fp16():
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
    from exp5_persistent_metal_bench import Source
    n, C = 4096, 128
    g = family_a(n, 0)
    lay = build_layout(g, "dual_tree", b=64)
    plan = leaf_plan(g, lay, 1.0)
    eng = V3Engine(lay, plan.far.numpy(), rank=8, p=16, groups=8, dtype=mx.float16)
    st = eng.compress(Source(g, lay).rows, C)
    p = BlockParams.from_torch(TriangleStack(1, C, C, seed=0).blocks[0], mx.float16)
    z = eng.block(st, p)
    mx.eval(z.near, z.core)
    del z
    import gc
    gc.collect()
    mx.clear_cache()
    base = mx.get_active_memory() - V3Engine.state_bytes(st)
    mx.reset_peak_memory()
    z = eng.block(st, p)
    mx.eval(z.near, z.core)
    peak = mx.get_peak_memory() - base
    assert bool(mx.all(mx.isfinite(z.core)))
    assert peak < 2.0 * 2 ** 30, peak / 2 ** 30


def test_v3_metal_near_kernel_parity():
    g = family_a(1024, 0)
    lay = build_layout(g, "dual_tree", b=64)
    from planar_trimul.persistent_h2 import Structure
    st = Structure(leaf_plan(g, lay, 1.0).far.numpy(), 64, np.ones((lay.m, 64)))
    rng = np.random.default_rng(0)
    A = mx.array(rng.standard_normal((st.n_near, 4, 64, 64)).astype(np.float32))
    B = mx.array(rng.standard_normal((st.n_near, 4, 64, 64)).astype(np.float32))
    ref = v3_metal.sparse_near_trimul_reference(A, B, st)
    for dt, tol in ((mx.float32, 1e-5), (mx.float16, 2e-3)):
        out = v3_metal.sparse_near_trimul(A.astype(dt), B.astype(dt), st).astype(mx.float32)
        assert float(mx.abs(out - ref).max() / mx.abs(ref).max()) < tol


def test_htree_storage_roundtrip():
    rng = np.random.default_rng(0)
    M, G, r, C = 16, 2, 4, 4
    far = np.ones((M, M), bool)
    for d in (-1, 0, 1):
        far[np.arange(max(0, -d), min(M, M - d)), np.arange(max(0, d), min(M, M + d))] = False
    fp = np.argwhere(far)
    U = _orthonormal(1, 1, M * 4, 2)[0, 0]  # a smooth global rank-2 field -> nested bases are exact
    cores = np.zeros((len(fp), C, r, r), np.float32)
    for i, (u, v) in enumerate(fp):
        blk = U[u * 4:(u + 1) * 4] @ U[v * 4:(v + 1) * 4].T
        cores[i] = blk[None]
    ht = build_htree(cores, fp, M, G)
    assert len(ht.blocks) < len(fp)
    rec = ht.to_flat(fp)
    assert np.linalg.norm(rec - cores) / np.linalg.norm(cores) < 1e-4
