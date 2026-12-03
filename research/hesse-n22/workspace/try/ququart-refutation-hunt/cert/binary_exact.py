"""Exact inertia checks for the two-label spectral separation formula."""

from fractions import Fraction as Q

from exact_candidate import Gaussian, I, ZERO, add, adjoint, cayley, matrix, multiply, scale, trace


def inertia(matrix):
    """Return the negative and zero eigenvalue counts by exact congruence."""
    A = [row.copy() for row in matrix]
    negative = 0
    while A:
        n = len(A)
        j = next((j for j in range(n) if A[j][j] != ZERO), None)
        if j is None:
            pair = next(((j,k) for j in range(n) for k in range(j+1,n)
                         if A[j][k] != ZERO), None)
            if pair is None:
                return negative, n
            j, k = pair
            # Replace e_j by e_j + alpha e_k to create a nonzero pivot.
            alpha = Gaussian.read(1 if A[j][k].re else [0,1])
            for i in range(n):
                A[i][j] += A[i][k] * alpha
            for i in range(n):
                A[j][i] += A[k][i] * alpha.conjugate()
        pivot = A[j][j].real()
        negative += pivot < 0
        keep = [i for i in range(n) if i != j]
        A = [[A[i][k] - A[i][j]*A[j][k]*(1/pivot) for k in keep] for i in keep]
    return negative, 0


def scores(witness, spectra):
    """Certify four eigenvalue enclosures per pair using approximate seeds."""
    W = [matrix(A) for A in witness]
    assert W and all(A == adjoint(A) for A in W)
    lower, upper = None, None
    seen = set()
    for i, j, centers in spectra:
        assert 0 <= i <= j < len(W) and (i,j) not in seen and len(centers) == 4
        seen.add((i,j))
        H = add(W[i], scale(W[j],-1))
        offset = trace(W[j])
        width = Q(1,10**11)
        lo = [Q(x) - width for x in centers]
        hi = [Q(x) + width for x in centers]
        for k, (a,b) in enumerate(zip(lo,hi)):
            count_a, _ = inertia(add(H,scale(I,-a)))
            count_b, zero_b = inertia(add(H,scale(I,-b)))
            assert count_a <= k < count_b+zero_b
        pair_lo = offset + max(sum(lo[k:]) for k in range(5))
        pair_hi = offset + max(sum(hi[k:]) for k in range(5))
        lower = pair_lo if lower is None else max(lower,pair_lo)
        upper = pair_hi if upper is None else max(upper,pair_hi)
    assert len(seen) == len(W)*(len(W)+1)//2
    return lower, upper


def verify_violation(witness, record):
    W = [matrix(A) for A in witness]
    U = cayley(record["chart"], record["denominator"])
    assert multiply(adjoint(U),U) == I
    labels = record["labels"]
    assert len(labels) == 4 and all(type(a) is int and 0 <= a < len(W) for a in labels)
    score = sum(U[i][k].conjugate()*W[a][i][j]*U[j][k]
                for k, a in enumerate(labels) for i in range(4) for j in range(4)).real()
    margin = score - Q(record["cap"])
    assert margin > 0
    return margin
