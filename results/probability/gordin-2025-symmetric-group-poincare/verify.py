from itertools import product, permutations
from math import factorial
from collections import Counter


def shuffle(code):
    x = list(range(len(code)+1))
    for j,k in enumerate(code,1):
        x = [k if u == j else j if u == k else u for u in x]
    return tuple(x)


for n in range(2,7):
    codes = list(product(*(range(j+1) for j in range(1,n))))
    table = {c:shuffle(c) for c in codes}
    assert set(table.values()) == set(permutations(range(n)))
    assert len(table) == factorial(n)
    paths = 0
    for code,x in table.items():
        for i in range(n-1):
            def change(v):
                return table[code[:i]+(v,)+code[i+1:]]
            mid = change(i+1)
            for v in range(i+2):
                y = change(v)
                assert all(sum(a != b for a,b in zip(z,mid)) in (0,2) for z in [x,y])
                paths += 1
    counts = Counter(tuple(sorted(a[:2])) for a in table.values())
    assert len(counts) == n*(n-1)//2 and set(counts.values()) == {2*factorial(n-2)}
    print(n, len(codes), "permutations,", paths, "resampling paths")
