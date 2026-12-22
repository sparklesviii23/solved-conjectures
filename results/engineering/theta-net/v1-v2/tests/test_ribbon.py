# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
import pytest
from sigma.ribbon import propose, decompose, genus_with_incidence, capped


def matching(n, edges):
    mate = np.full(n, -1, np.int32)
    for i, j in edges:
        mate[i] = j
        mate[j] = i
    return mate


def test_cycle_and_handle():
    m = matching(50, [(1, 47), (2, 46), (7, 19), (8, 18), (26, 38), (27, 37)])
    v = decompose(m)
    assert v.genus == 0 and len(v.boundary) == 7 and len(v.stacks) == 3
    assert v.degree[v.face[4]] == 3 and v.arc[4] != v.arc[23] and v.face[4] == v.face[23]
    assert v.parent[v.face[10]] == v.parent[v.face[30]]
    assert genus_with_incidence(m, 4, 23) == 0
    assert genus_with_incidence(m, 10, 30) == 1
    assert decompose(matching(20, [(1, 11), (4, 16)])).genus == 1


@pytest.mark.parametrize("n", [52, 80, 81, 128, 245])
def test_faces(n):
    x = np.random.default_rng(n).integers(0, 4, n)
    v = propose(x)
    assert v.graph.genus == 0 and len(v.graph.boundary) == len(v.part.pairs) + 1
    assert np.max(abs(v.mass - v.mass.T)) == 0
    assert np.max(v.mass.sum(1) - v.part.open) < 1.0e-6
    assert np.all(v.mass >= 0) and np.isfinite(v.score).all()
    assert len(set(v.selected.ravel())) == 2 * len(v.selected)
    for i, j in v.active[:100]:
        assert j - i >= 12 and v.score[i, j] == v.score[j, i]
        assert genus_with_incidence(v.part.mates, i, j) == int(v.kind[i, j] != 1)
    assert not len(propose(x, enabled=False).selected)


def test_unit_capacity_and_zero():
    x = np.arange(36) % 4
    u = np.array([0.0, 0.2, 1.0] * 12)
    z = capped(x, u)
    assert np.max(z.sum(1) - u) < 1.0e-10 and np.max(z[::3]) == 0


def integer_det(matrix):
    # Fraction-free elimination gives an independent integral check.
    rows = matrix.astype(object)
    sign = prior = 1
    n = len(rows)
    if n == 0:
        return 1
    for i in range(n - 1):
        if rows[i, i] == 0:
            k = next((k for k in range(i + 1, n) if rows[k, i] != 0), None)
            if k is None:
                return 0
            rows[[k, i]] = rows[[i, k]]
            sign = -sign
        pivot = rows[i, i]
        block = rows[i + 1 :, i + 1 :] * pivot - rows[i + 1 :, i, None] * rows[i, None, i + 1 :]
        assert np.all(block % prior == 0)
        rows[i + 1 :, i + 1 :] = block // prior
        prior = pivot
    return sign * rows[-1, -1]


@pytest.mark.parametrize("n", [10, 70, 95, 156, 288])
def test_integral_boundary_basis(n):
    from sigma.ribbon import face_basis

    v = propose(np.random.default_rng(n + 1).integers(0, 4, n))
    q = face_basis(v)
    m = len(v.part.pairs)
    assert q.basis.shape == (m, m) and abs(integer_det(q.basis)) == 1
    assert np.all(q.distance == q.distance.T)
    for i, j in q.dual:
        assert q.distance[i, j] == 1
    assert np.array_equal(v.separation, q.distance[v.graph.face[:, None], v.graph.face])
