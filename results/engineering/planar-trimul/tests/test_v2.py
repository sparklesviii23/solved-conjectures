"""v2 tests: dual-tree partition, persistent compressed state, Metal kernels, memory."""
import numpy as np
import pytest
import torch

mx = pytest.importorskip("mlx.core")

from planar_trimul import build_layout, leaf_plan, tree_partition  # noqa: E402
from planar_trimul.planar_layout import nested_core, vertex_tree  # noqa: E402
from planar_trimul.layer import TriangleStack  # noqa: E402
from planar_trimul.persistent_h2 import BlockParams, PersistentH2, Structure, dense_block_mlx  # noqa: E402
from planar_trimul import metal_kernels as mk  # noqa: E402
from graph_families import PairGenerator, family_a, family_b  # noqa: E402


# ----------------------------------------------------------------------------- dual tree
def test_nested_core_and_vertex_tree():
    g = family_b(1024, seed=3, genus=2)
    core, bridges = nested_core(g)
    assert len(bridges) > 0
    i, j = core[:, 0], core[:, 1]
    # kept arcs pairwise non-crossing: no i1 < i2 < j1 < j2
    cross = (i[:, None] < i[None, :]) & (i[None, :] < j[:, None]) & (j[:, None] < j[None, :])
    assert not cross.any()
    parent = vertex_tree(g.n, core)
    # the subtree of an opening end i is exactly the interval [i, j]: every vertex inside has an
    # ancestor chain that reaches i before leaving the interval
    for a, b in core[:50]:
        for v in range(a + 1, b + 1):
            x = v
            while x != a:
                x = parent[x]
                assert x >= a or x == -1
                if x == -1:
                    raise AssertionError("vertex escapes its enclosing arc")


@pytest.mark.parametrize("fam", ["A", "B"])
def test_dual_tree_degree_and_sparsity_bounded(fam):
    make = family_a if fam == "A" else (lambda n, s: family_b(n, s, 2))
    deg, csp = [], []
    for n in (1024, 2048, 4096, 8192):
        g = make(n, 0)
        lay = build_layout(g, "dual_tree", b=64, pow2_leaves=True)
        assert sorted(lay.perm.tolist()) == list(range(lay.n_pad))
        plan = leaf_plan(g, lay, eta=1.0)
        deg.append(plan.near_degree)
        csp.append(tree_partition(g, lay, eta=1.0).sparsity_constant())
    assert max(deg) <= 12, deg
    assert max(csp) <= 20, csp
    assert csp[-1] <= csp[0] * 3, csp  # no growth with N (spectral order: 13 -> 66 -> 212)


def test_dual_tree_leaves_are_preorder_intervals():
    g = family_a(2000, seed=5)
    lay = build_layout(g, "dual_tree", b=64)
    for u in range(lay.m):
        real = lay.perm[u * 64:(u + 1) * 64]
        real = real[real < g.n]
        assert np.array_equal(real, np.arange(real.min(), real.max() + 1))


# ----------------------------------------------------------------------------- persistent state
def _setup(n=256, C=16, depth=2, fam=family_a, b=32, seed=4):
    g = fam(n, 0)
    lay = build_layout(g, "dual_tree", b=b)
    plan = leaf_plan(g, lay, 1.0)
    gen = PairGenerator(g, seed=seed, noise=1e-3)
    z0 = torch.stack([gen.channel(0, i) for i in range(C)], -1)
    z0 = z0 / z0.std()
    stack = TriangleStack(depth, C, C, seed=0)
    zp, mask = TriangleStack.to_leaf_order(z0, lay)
    with torch.no_grad():
        ref = stack(zp, mask).numpy()
    real = lay.perm < lay.n
    return lay, plan, stack, zp, mask, ref, np.ix_(real, real)


def _run(lay, plan, stack, zp, r, dtype=None, **kw):
    eng = PersistentH2(lay, plan.far.numpy(), rank=r, dtype=dtype, **kw)
    params = [BlockParams.from_torch(b, dtype) for b in stack.blocks]
    z = eng.run(eng.compress_dense(zp.numpy()), params)
    return np.array(eng.decompress(z).astype(mx.float32)), eng


@pytest.mark.parametrize("depth", [1, 4])
def test_persistent_exact_at_full_rank_fp32(depth):
    lay, plan, stack, zp, mask, ref, R = _setup(depth=depth)
    out, eng = _run(lay, plan, stack, zp, r=32)
    assert eng.n_far > 0
    err = np.linalg.norm(out[R] - ref[R]) / np.linalg.norm(ref[R])
    assert err < 1e-4, err


def test_persistent_exact_at_full_rank_fp16():
    lay, plan, stack, zp, mask, ref, R = _setup(depth=2)
    out, _ = _run(lay, plan, stack, zp, r=32, dtype=mx.float16)
    err = np.linalg.norm(out[R] - ref[R]) / np.linalg.norm(ref[R])
    assert err < 5e-3, err


def test_persistent_metal_and_mlx_paths_agree():
    """At r = b both paths are exact; at r < b they differ only by the basis sensitivity to round-off
    (a 1e-7 change in the sketch can rotate the truncated subspace), so they agree to truncation level."""
    lay, plan, stack, zp, mask, ref, R = _setup(depth=2, b=32)
    a, _ = _run(lay, plan, stack, zp, r=32, use_metal=True)
    b, _ = _run(lay, plan, stack, zp, r=32, use_metal=False)
    assert np.abs(a - b).max() / np.abs(b).max() < 1e-5
    a, _ = _run(lay, plan, stack, zp, r=8, use_metal=True)
    b, _ = _run(lay, plan, stack, zp, r=8, use_metal=False)
    ea = np.linalg.norm(a[R] - ref[R]) / np.linalg.norm(ref[R])
    eb = np.linalg.norm(b[R] - ref[R]) / np.linalg.norm(ref[R])
    assert abs(ea - eb) < 1e-2 and max(ea, eb) < 0.05, (ea, eb)


def test_persistent_48_block_drift_r16():
    lay, plan, stack, zp, mask, ref, R = _setup(n=512, C=128, depth=48)
    out, _ = _run(lay, plan, stack, zp, r=16)
    err = np.linalg.norm(out[R] - ref[R]) / np.linalg.norm(ref[R])
    assert err < 0.015, err


def test_state_never_holds_dense_pairs():
    lay, plan, stack, zp, mask, ref, R = _setup(n=1024, C=16, depth=1, b=64)
    eng = PersistentH2(lay, plan.far.numpy(), rank=8)
    st = eng.compress_dense(zp.numpy())
    dense_bytes = lay.n_pad ** 2 * 16 * 4
    assert st.nbytes() < 0.5 * dense_bytes
    assert st.near.shape[0] == eng.st.n_near < lay.m ** 2 // 2


def test_dense_mlx_block_matches_torch():
    lay, plan, stack, zp, mask, ref, R = _setup(depth=2)
    z = mx.array(zp.numpy())
    for blk in stack.blocks:
        z = dense_block_mlx(z, BlockParams.from_torch(blk), mx.array(mask.numpy()), row_chunk=64)
    assert np.linalg.norm(np.array(z)[R] - ref[R]) / np.linalg.norm(ref[R]) < 1e-5


# ----------------------------------------------------------------------------- Metal kernels
def _close(out, ref, tol):
    out = np.array(out.astype(mx.float32)).astype(np.float64)
    return np.abs(out - ref).max() / np.abs(ref).max() < tol


@pytest.mark.parametrize("dtype,tol", [("float32", 1e-5), ("float16", 2e-3)])
@pytest.mark.parametrize("b", [32, 64])
def test_metal_near_kernel(dtype, tol, b):
    g = family_a(1024, 0)
    lay = build_layout(g, "dual_tree", b=b)
    st = Structure(leaf_plan(g, lay, 1.0).far.numpy(), b, np.ones((lay.m, b)))
    rng = np.random.default_rng(0)
    A = rng.standard_normal((st.n_near, 8, b, b))
    B = rng.standard_normal((st.n_near, 8, b, b))
    offs, ea, eb = (np.array(x) for x in mk.near_csr(st))
    ref = np.zeros_like(A)
    for e in range(st.n_near):  # independent float64 reference
        for t in range(offs[e], offs[e + 1]):
            ref[e] += A[ea[t]] @ B[eb[t]].transpose(0, 2, 1)
    dt = getattr(mx, dtype)
    out = mk.sparse_near_trimul(mx.array(A.astype(np.float32)).astype(dt), mx.array(B.astype(np.float32)).astype(dt), st)
    assert _close(out, ref, tol)


@pytest.mark.parametrize("dtype,tol", [("float32", 1e-5), ("float16", 2e-3)])
def test_metal_core_project_reconstruct(dtype, tol):
    rng = np.random.default_rng(1)
    dt = getattr(mx, dtype)
    M, C, r, b, F = 6, 8, 16, 64, 10
    PA, PB = rng.standard_normal((M * M, C, r, r)), rng.standard_normal((M * M, C, r, r))
    ref = np.einsum("ukcpt,vkcqt->uvcpq", PA.reshape(M, M, C, r, r), PB.reshape(M, M, C, r, r)).reshape(M * M, C, r, r)
    f = lambda x: mx.array(x.astype(np.float32)).astype(dt)  # noqa: E731
    assert _close(mk.core_contract(f(PA), f(PB), M), ref, tol)
    X = rng.standard_normal((F, b, b, C))
    qu, qv = rng.standard_normal((F, C, b, r)) / 8, rng.standard_normal((F, C, b, r)) / 8
    S = rng.standard_normal((F, C, r, r))
    assert _close(mk.project_blocks(f(X), f(qu), f(qv)), np.einsum("fcip,fijc,fcjq->fcpq", qu, X, qv), tol)
    assert _close(mk.reconstruct_blocks(f(S), f(qu), f(qv)), np.einsum("fcip,fcpq,fcjq->fijc", qu, S, qv), tol)


# ----------------------------------------------------------------------------- memory
def test_peak_memory_below_dense_at_4096():
    """Persistent block peak (state + temporaries) vs the dense lower bound z + a + b + y = 4 N^2 C."""
    n, C, b, r = 4096, 128, 64, 8
    g = family_a(n, 0)
    lay = build_layout(g, "dual_tree", b=b)
    plan = leaf_plan(g, lay, 1.0)
    eng = PersistentH2(lay, plan.far.numpy(), rank=r, dtype=mx.float16)
    x = np.linspace(0, 1, lay.n_pad, dtype=np.float32)
    taus = np.linspace(2, 40, C, dtype=np.float32)

    def row_block(u):
        d = np.abs(x[u * b:(u + 1) * b, None] - x[None, :]) * n
        return np.exp(-d[:, :, None] / taus)

    mx.reset_peak_memory()
    st = eng.compress(row_block, C)
    p = BlockParams.from_torch(TriangleStack(1, C, C, seed=0).blocks[0], mx.float16)
    z = eng.block(st, p)
    mx.eval(z.near, z.core)
    peak = mx.get_peak_memory()
    dense_lower_bound = 4 * lay.n_pad ** 2 * C * 2  # fp16 z, a, b, y
    assert peak < dense_lower_bound, (peak / 2 ** 30, dense_lower_bound / 2 ** 30)
