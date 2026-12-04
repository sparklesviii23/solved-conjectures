"""Exact counts in the analytic counterexample; PROOF.md establishes the ranks."""
from functools import lru_cache

@lru_cache(None)
def gaussian(n, k, q):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return gaussian(n - 1, k - 1, q) + q**k * gaussian(n - 1, k, q)

def projective_puncture(rank, q):
    ns = [gaussian(rank, k, q) for k in range(rank + 1)]
    ns[1] -= 1
    ns[-2] -= 1
    return ns

def verify(r, q, expected):
    a, b = projective_puncture(r, q), projective_puncture(8, 2)
    def get(x, j):
        return x[j] if 0 <= j < len(x) else 0
    defect = [0, 1] + [get(a, d-1) + get(b, d-1) + int(d == 2)
                       for d in range(2, r + 9)]
    assert tuple(defect[3:6]) == expected
    assert defect[3] > defect[4] < defect[5]
    print(f"PG({r-1},{q})−p + PG(7,2)−p: rank={r+8}; n={a[1]+b[1]}; defect={defect}")

if __name__ == "__main__":
    verify(3, 512, (273451, 97156, 200787))
    verify(4, 19, (148717, 104394, 200788))
    q = 32
    verify(4, q, (gaussian(4, 2, q) + 10795, q**3+q**2+q+97155, 200788))
    assert [q for q in range(1, 200) if q**4+q**2+1>86360 and q**3+q**2+q<103633]==list(range(18,47))
