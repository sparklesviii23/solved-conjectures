"""Exact finite replay; no packages. The all-n argument is in README.md."""
from itertools import permutations, combinations
from math import comb

def admissible(p):
    # A proper direct-sum cut occurs exactly when the first j entries are [1,j].
    if any(max(p[:j]) == j for j in range(1, len(p))):
        return False
    if any(x > y > z for x,y,z in combinations(p,3)):
        return False
    return not any(a < d < b < c for a,b,c,d in combinations(p,4))

def words(n):
    yield (n,) + tuple(range(1,n))
    for i,j,k in combinations(range(n),3):
        r,t,d,h = i+1, k-i-1, j-i, n-k-1
        assert (r-1,r+d-1,r+t) == (i,j,k)
        yield tuple(range(t+1,t+r+1)) + tuple(range(1,t-d+1)) + (n,) + tuple(range(t-d+1,t+1)) + tuple(range(t+r+1,t+r+h+1))

if __name__ == '__main__':
    for n in range(1,10):
        actual = {p for p in permutations(range(1,n+1)) if admissible(p)}
        model = list(words(n))
        assert set(model)==actual and len(model)==len(actual)==1+comb(n,3)
        print(f'n={n}: {len(actual)} indecomposable avoiders, set equality OK')
