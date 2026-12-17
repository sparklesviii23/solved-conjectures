import numpy as np
import pytest
import scipy.linalg
import torch

from planar_trimul import (ORDERINGS, BlockPlan, Graph, H2Config, H2Operator, Sketch, build_layout,
                           dense_trimul, fwht, h2_trimul, leaf_plan, tree_partition)
from planar_trimul.htree_trimul import htree_trimul
from planar_trimul.layer import TriangleMultiplication, TriangleStack
from planar_trimul import triton_kernels as tk
from graph_families import family_a, family_b


def _data(C, n, seed=0, dtype=torch.float32):
    g = torch.Generator().manual_seed(seed)
    return (torch.randn(C, n, n, generator=g, dtype=dtype), torch.randn(C, n, n, generator=g, dtype=dtype))


@pytest.fixture(scope="module")
def graph():
    return family_b(300, seed=3)


def test_permutation_exactness_dense():
    A, B = _data(3, 40, dtype=torch.float64)
    p = torch.randperm(40, generator=torch.Generator().manual_seed(1))
    P = lambda X: X[:, p][:, :, p]
    for direction in ("outgoing", "incoming"):
        lhs = P(dense_trimul(A, B, direction))
        rhs = dense_trimul(P(A), P(B), direction)
        assert torch.allclose(lhs, rhs, atol=1e-12, rtol=0)


def test_layout_roundtrip(graph):
    for ordering in ORDERINGS:
        lay = build_layout(graph, ordering, b=32)
        assert sorted(lay.perm.tolist()) == list(range(lay.n_pad))
        X = torch.randn(2, graph.n, graph.n)
        assert torch.equal(lay.unpermute(lay.permute(X)), X)
        pad = lay.permute(X)[:, lay.perm >= graph.n]
        assert torch.count_nonzero(pad) == 0


@pytest.mark.parametrize("ordering", ORDERINGS)
@pytest.mark.parametrize("sketch", ["gaussian", "rademacher", "srht"])
@pytest.mark.parametrize("basis", ["svd", "qr"])
def test_full_rank_recovery(graph, ordering, sketch, basis):
    lay = build_layout(graph, ordering, b=32)
    plan = leaf_plan(graph, lay, eta=1.0)
    A, B = _data(4, graph.n, seed=2)
    for direction in ("outgoing", "incoming"):
        Y = h2_trimul(A, B, lay, plan, H2Config(rank=32, sketch=sketch, basis=basis), direction)
        err = (Y - dense_trimul(A, B, direction)).abs().max().item()
        assert err < 1e-4, (ordering, sketch, basis, direction, err)


def test_far_field_present(graph):
    lay = build_layout(graph, "planar_2d_spectral", b=32)
    assert leaf_plan(graph, lay, eta=1.0).far_fraction > 0.2


def test_empty_far_mask_is_exact(graph):
    lay = build_layout(graph, "planar_2d_spectral", b=32)
    plan = BlockPlan.from_far(np.zeros((lay.m, lay.m), bool), lay.b)
    # float64: the only difference from dense is the summation order of the k-blocks
    A, B = _data(4, graph.n, seed=4, dtype=torch.float64)
    for direction in ("outgoing", "incoming"):
        Y = h2_trimul(A, B, lay, plan, H2Config(rank=4), direction)
        assert (Y - dense_trimul(A, B, direction)).abs().max().item() < 1e-5
    # float32: agreement to round-off relative to the output scale
    A, B = _data(4, graph.n, seed=4)
    Y = h2_trimul(A, B, lay, plan, H2Config(rank=4))
    ref = dense_trimul(A, B)
    assert ((Y - ref).abs().max() / ref.abs().max()).item() < 1e-5


def test_incoming_is_outgoing_of_transposes(graph):
    lay = build_layout(graph, "planar_2d_spectral", b=32)
    plan = leaf_plan(graph, lay, eta=1.0)
    A, B = _data(2, graph.n, seed=5, dtype=torch.float64)
    cfg = H2Config(rank=8)
    Yin = h2_trimul(A, B, lay, plan, cfg, "incoming")
    Yout = h2_trimul(A.transpose(-1, -2), B.transpose(-1, -2), lay, plan, cfg, "outgoing")
    assert torch.allclose(Yin, Yout, atol=1e-12, rtol=0)


def test_low_rank_far_field_exact_when_rank_suffices():
    """If every far block of A and B has rank <= r inside the shared bases, r-compression is exact."""
    g = family_a(256, seed=1)
    lay = build_layout(g, "planar_2d_spectral", b=32)
    plan = leaf_plan(g, lay, eta=1.0)
    n = 256
    gen = torch.Generator().manual_seed(0)
    # global rank-3 matrices: every block (hence every block row / column) has rank <= 3
    A = torch.einsum("cir,cjr->cij", torch.randn(2, n, 3, generator=gen, dtype=torch.float64),
                     torch.randn(2, n, 3, generator=gen, dtype=torch.float64))
    B = torch.einsum("cir,cjr->cij", torch.randn(2, n, 3, generator=gen, dtype=torch.float64),
                     torch.randn(2, n, 3, generator=gen, dtype=torch.float64))
    Y = h2_trimul(A, B, lay, plan, H2Config(rank=6))
    ref = dense_trimul(A, B)
    assert ((Y - ref).norm() / ref.norm()).item() < 1e-10


@pytest.mark.parametrize("direction", ["outgoing", "incoming"])
@pytest.mark.parametrize("basis,rank", [("qr", 5), ("svd", 16)])
def test_gradcheck(direction, basis, rank):
    g = family_a(64, seed=0)
    lay = build_layout(g, "linear_1d", b=16)
    far = np.zeros((4, 4), bool)
    far[0, 2:] = far[2:, 0] = True
    far[1, 3] = far[3, 1] = True
    plan = BlockPlan.from_far(far, 16)
    cfg = H2Config(rank=rank, basis=basis)
    op = H2Operator(plan, cfg, "cpu", torch.float64)
    A, B = _data(1, 64, seed=7, dtype=torch.float64)
    A.requires_grad_(True)
    B.requires_grad_(True)
    w = torch.randn(1, 64, 64, dtype=torch.float64)

    def f(a, b):
        return (h2_trimul(a, b, lay, plan, cfg, direction, op=op) * w).sum()

    assert torch.autograd.gradcheck(f, (A, B), eps=1e-6, atol=1e-5, rtol=1e-4)


def test_htree_exact_at_full_rank(graph):
    lay = build_layout(graph, "planar_2d_spectral", b=32, pow2_leaves=True)
    part = tree_partition(graph, lay, eta=1.0)
    assert sum(len(f) for f in part.far) > 0
    A, B = _data(2, graph.n, seed=8, dtype=torch.float64)
    for mode in ("h_dense", "hh"):
        for direction in ("outgoing", "incoming"):
            Y = htree_trimul(A, B, lay, part, r=10 ** 6, direction=direction, mode=mode)
            assert (Y - dense_trimul(A, B, direction)).abs().max().item() < 1e-9


def test_fwht_matches_hadamard():
    x = torch.randn(5, 64, dtype=torch.float64)
    H = torch.from_numpy(scipy.linalg.hadamard(64)).double() / 8.0
    assert torch.allclose(fwht(x), x @ H.T, atol=1e-12)


def test_srht_norm_preservation():
    # s = b: S H D is orthogonal on each block, so norms are preserved exactly
    sk = Sketch("srht", 1, 64, 64, seed=0, dtype=torch.float64)
    x = torch.randn(200, 64, dtype=torch.float64)
    ratio = sk.right(x).norm(dim=1) / x.norm(dim=1)
    assert torch.allclose(ratio, torch.ones_like(ratio), atol=1e-12)
    # s < b: unbiased squared norm and concentration (JL with eps = 0.5 at s = 32)
    sk = Sketch("srht", 1, 64, 32, seed=1, dtype=torch.float64)
    ratio = sk.right(x).norm(dim=1) / x.norm(dim=1)
    assert abs((ratio ** 2).mean().item() - 1) < 0.1
    assert ((ratio > 0.5) & (ratio < 1.5)).float().mean().item() > 0.99


def test_triton_references_match_terms(graph):
    lay = build_layout(graph, "planar_2d_spectral", b=32)
    plan = leaf_plan(graph, lay, eta=1.0)
    op = H2Operator(plan, H2Config(rank=8), "cpu", torch.float64)
    A, B = _data(2, graph.n, seed=9, dtype=torch.float64)
    Ap, Bp = lay.permute(A), lay.permute(B)
    _, terms = op(Ap, Bp, return_terms=True)
    tri = tk.near_triples(op.plan.nidx, op.plan.nval)
    assert torch.allclose(tk.near_field(Ap, Bp, tri, 32), terms["near_near"], atol=1e-10)


def test_stack_permute_once_equals_original_order():
    g = family_a(100, seed=2)
    lay = build_layout(g, "planar_2d_spectral", b=32)
    torch.manual_seed(0)
    stack = TriangleStack(depth=4, c_z=8, c_h=8).double()
    z = torch.randn(100, 100, 8, dtype=torch.float64)
    ref = stack(z)
    zp, mask = TriangleStack.to_leaf_order(z, lay)
    out = TriangleStack.from_leaf_order(stack(zp, mask), lay)
    assert torch.allclose(out, ref, atol=1e-10)


def test_mlx_matches_torch(graph):
    from planar_trimul import mlx_kernels as mk
    if not mk.available():
        pytest.skip("mlx not installed")
    import mlx.core as mx
    lay = build_layout(graph, "planar_2d_spectral", b=32)
    plan = leaf_plan(graph, lay, eta=1.0)
    op = H2Operator(plan, H2Config(rank=32), "cpu", torch.float32)
    A, B = _data(3, graph.n, seed=10)
    Ap, Bp = lay.permute(A), lay.permute(B)
    ref = dense_trimul(Ap, Bp)
    Y = mk.MLXH2(op)(mx.array(Ap.numpy()), mx.array(Bp.numpy()))
    err = np.abs(np.array(Y) - ref.numpy()).max()
    assert err < 1e-3, err
    op8 = H2Operator(plan, H2Config(rank=8), "cpu", torch.float32)
    Y8 = np.array(mk.MLXH2(op8)(mx.array(Ap.numpy()), mx.array(Bp.numpy())))
    T8 = op8(Ap, Bp).numpy()
    assert np.linalg.norm(Y8 - T8) / np.linalg.norm(T8) < 1e-3


def test_inplace_inference_path_matches_autograd_path(graph):
    lay = build_layout(graph, "planar_2d_spectral", b=32)
    plan = leaf_plan(graph, lay, eta=1.0)
    op = H2Operator(plan, H2Config(rank=8), "cpu", torch.float64)
    A, B = _data(3, graph.n, seed=11, dtype=torch.float64)
    Ap, Bp = lay.permute(A), lay.permute(B)
    y_grad_path = op(Ap, Bp)
    with torch.no_grad():
        y_inplace = op(Ap, Bp)
    assert torch.allclose(y_grad_path, y_inplace, atol=1e-11, rtol=0)
    assert torch.equal(Ap, lay.permute(A))  # inputs untouched
