"""Tamper tests: an independent float64 NumPy verifier must accept correct outputs and reject
every corrupted one; structural claims (edge override, random-order control) are checked directly."""
import numpy as np
import pytest
import torch

from planar_trimul import ORDERINGS, H2Config, H2Operator, build_layout, dense_trimul, h2_trimul, leaf_plan
from planar_trimul.admissibility import edge_block_mask
from graph_families import PairGenerator, family_a, family_b


def brute_force(A: np.ndarray, B: np.ndarray, direction: str) -> np.ndarray:
    """Literal triple sum over (i, j, k), one channel at a time."""
    C, n, _ = A.shape
    Y = np.zeros((C, n, n))
    for c in range(C):
        for i in range(n):
            for j in range(n):
                if direction == "outgoing":
                    Y[c, i, j] = sum(A[c, i, k] * B[c, j, k] for k in range(n))
                else:
                    Y[c, i, j] = sum(A[c, k, i] * B[c, k, j] for k in range(n))
    return Y


def verify(A, B, Y, direction, tol=1e-9) -> bool:
    A, B, Y = (np.asarray(x, dtype=np.float64) for x in (A, B, Y))
    ref = np.einsum("cik,cjk->cij", A, B) if direction == "outgoing" else np.einsum("cki,ckj->cij", A, B)
    return bool(np.linalg.norm(Y - ref) <= tol * np.linalg.norm(ref))


@pytest.fixture(scope="module")
def setup():
    g = family_b(256, seed=4)
    lay = build_layout(g, "planar_2d_spectral", b=32)
    plan = leaf_plan(g, lay, eta=1.0)
    gen = torch.Generator().manual_seed(3)
    A = torch.randn(2, 256, 256, generator=gen, dtype=torch.float64)
    B = torch.randn(2, 256, 256, generator=gen, dtype=torch.float64)
    return g, lay, plan, A, B


def test_brute_force_agrees_with_einsum_and_dense():
    gen = torch.Generator().manual_seed(0)
    A = torch.randn(2, 9, 9, generator=gen, dtype=torch.float64)
    B = torch.randn(2, 9, 9, generator=gen, dtype=torch.float64)
    for direction in ("outgoing", "incoming"):
        bf = brute_force(A.numpy(), B.numpy(), direction)
        assert verify(A, B, bf, direction, 1e-12)
        assert np.allclose(dense_trimul(A, B, direction).numpy(), bf, atol=1e-12)


def test_verifier_accepts_correct_outputs(setup):
    g, lay, plan, A, B = setup
    for direction in ("outgoing", "incoming"):
        Y = h2_trimul(A, B, lay, plan, H2Config(rank=32), direction)
        assert verify(A, B, Y, direction)


def test_verifier_rejects_tampering(setup):
    g, lay, plan, A, B = setup
    Y = h2_trimul(A, B, lay, plan, H2Config(rank=32))
    assert verify(A, B, Y, "outgoing")
    bad = Y.clone()
    bad[1, 17, 200] += 1e-3 * Y.abs().max()
    assert not verify(A, B, bad, "outgoing")
    assert not verify(A, B, Y, "incoming")  # direction swap
    assert not verify(A, B, Y.transpose(-1, -2), "outgoing")  # output transposed
    assert not verify(A, B, A @ B, "outgoing")  # missing transpose on B
    wrong = lay.perm.copy()
    wrong[[0, 1]] = wrong[[1, 0]]
    lay_bad = type(lay)(**{**lay.__dict__, "perm": wrong})
    # contracting in one order and unpermuting with another must be caught
    Y_mixed = lay.unpermute(lay_bad.permute(A) @ lay_bad.permute(B).transpose(-1, -2))
    assert not verify(A, B, Y_mixed, "outgoing")


@pytest.mark.parametrize("term", ["near_near", "near_far", "far_near", "far_far"])
def test_each_of_the_four_terms_is_required(setup, term):
    g, lay, plan, A, B = setup
    op = H2Operator(plan, H2Config(rank=32), "cpu", torch.float64)
    Ap, Bp = lay.permute(A), lay.permute(B)
    Y, terms = op(Ap, Bp, return_terms=True)
    assert verify(Ap, Bp, Y, "outgoing")
    assert terms[term].norm() > 1e-3 * Y.norm()
    assert not verify(Ap, Bp, Y - terms[term], "outgoing", tol=1e-3)


def test_edge_override_holds_for_every_edge():
    for g in (family_a(1024, 0), family_b(1024, 1, genus=2)):
        for o in ORDERINGS:
            lay = build_layout(g, o, b=64)
            for eta in (0.8, 1.0, 1.5, 2.0):
                plan = leaf_plan(g, lay, eta=eta)
                leaf = lay.leaf_of_vertex()
                far = plan.far.numpy()
                assert not far[leaf[g.edges[:, 0]], leaf[g.edges[:, 1]]].any()
                assert not np.diag(far).any()
                assert (far == far.T).all()
                assert (edge_block_mask(g, lay) & far).sum() == 0


def test_random_ordering_is_the_worst():
    """Random order: (almost) no admissible far field, and the least compressible off-diagonal blocks."""
    g = family_a(1024, seed=0)
    gen = PairGenerator(g, seed=1, noise=1e-3, kinds=("heat", "yukawa"))
    A, _ = gen.chunk(0, 4)
    energy, far = {}, {}
    for o in ORDERINGS:
        lay = build_layout(g, o, b=64)
        far[o] = leaf_plan(g, lay, eta=1.0).far_fraction
        M, b = lay.m, lay.b
        blk = lay.permute(A).view(4, M, b, M, b).permute(0, 1, 3, 2, 4)
        uu, vv = np.meshgrid(np.arange(M), np.arange(M), indexing="ij")
        sv = torch.linalg.svdvals(blk[:, torch.as_tensor(np.abs(uu - vv) > 1)]).double() ** 2
        energy[o] = float(sv[..., :8].sum() / sv.sum())
    assert far["random"] < 0.05 < min(far["planar_2d_spectral"], far["linear_1d"])
    assert energy["random"] < min(energy["planar_2d_spectral"], energy["linear_1d"])
