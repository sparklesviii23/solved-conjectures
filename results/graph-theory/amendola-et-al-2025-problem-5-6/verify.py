"""Exact scaled recurrence and a finite (potentially large) identity test."""
from fractions import Fraction
from itertools import combinations, product


def pairs(n):
    return set(combinations(range(n), 2))


def skeleton(arrows):
    return {tuple(sorted(e)) for e in arrows}


def obstruction(n, H, X, bound):
    """H lists nonloop arrows as (source, target). X is a matrix."""
    indices = range(n)
    missing = pairs(n) - skeleton(H)
    T = H | missing

    def sym(A, S, i, j):
        return sum(A[i][l]*S[l][j]+A[j][l]*S[l][i] for l in indices)

    # Store coefficients multiplied by 2**r.
    S = [[[int(i == j) for j in indices] for i in indices]]
    B = [None]
    for r in range(1, bound+1):
        S.append([[sym(X, S[-1], i, j) for j in indices] for i in indices])
        A = [[0]*n for _ in indices]
        for i in indices:
            for j in indices:
                if i != j and (j, i) not in T:
                    continue
                value = 2*S[r][i][j] - sum(sym(B[k], S[r-k], i, j) for k in range(1, r))
                if i == j:
                    assert value % 2 == 0
                    value //= 2
                A[i][j] = value
        B.append(A)
        for j, i in sorted(missing):
            if A[i][j]:
                return r, (i, j), Fraction(A[i][j], 2**r)
    return None


def equivalent(n, G, H):
    """Deterministic grid test. Assumes simple graphs with implicit loops."""
    if skeleton(G) != skeleton(H):
        return False
    if G == H or skeleton(H) == pairs(n):
        return True
    N = n*(n+1)//2
    D = N*(N-1)+1
    entries = sorted(G) + [(i, i) for i in range(n)]
    # A polynomial of degree at most D vanishing on this entire grid is zero.
    for values in product(range(D+1), repeat=len(entries)):
        X = [[0]*n for _ in range(n)]
        for (j, i), v in zip(entries, values):
            X[i][j] = v
        if obstruction(n, H, X, D):
            return False
    return True


if __name__ == "__main__":
    cycle = {(0, 1), (1, 2), (2, 0)}
    assert equivalent(3, cycle, pairs(3))
    assert not equivalent(3, cycle, {(0, 1), (1, 2)})
    print("Triangle orientations agree. Different skeletons rejected.")
    H = {(0, 1), (1, 2), (1, 3), (3, 2)}
    X = [[1, 0, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]]
    witness = obstruction(4, H, X, 6)
    print("Twin reversal (degree, zero-based matrix entry, coefficient):", witness)
    assert witness[:2] == (4, (3, 0))
