from fractions import Fraction as Q
from functools import lru_cache
from math import prod


def tensor(A,B):
    return tuple(tuple(x*y for x in row for y in line) for row in A for line in B)


@lru_cache(None)
def peaks(A):
    if not A:
        return {0},1
    m = max(abs(x) for row in A for x in row)
    values = set()
    count = 0
    for i, row in enumerate(A):
        for j, x in enumerate(row):
            if abs(x) != m:
                continue
            B = tuple(tuple(a-r[j]*row[l]/x for l,a in enumerate(r) if l != j)
                      for k,r in enumerate(A) if k != i)
            future, paths = peaks(B)
            values.update(max(m,v) for v in future)
            count += paths
    return values, count


params = [Q(2,5),Q(7,8),Q(1,7),Q(3,5)]
for n in range(1,5):
    A = ((Q(1),),)
    for t in params[:n]:
        A = tensor(A, ((1,t),(-t,1)))
    # Reverse rows to avoid relying on diagonal pivot locations.
    values, paths = peaks(A[::-1])
    assert values == {prod(1+t*t for t in params[:n])}
    print(len(A), "rows,",paths,"pivot paths, peak",values.pop())
