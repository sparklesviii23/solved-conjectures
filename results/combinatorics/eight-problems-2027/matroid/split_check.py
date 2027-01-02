"""Finite two-block checks for split.md. Python 3.10+, standard library."""
from itertools import product, combinations_with_replacement
from collections import Counter

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def label(columns, z, u, dim):
    # 0 = empty intersection, 1,2,3 = three lines, 4 = full plane.
    span = {0}
    for x in columns:
        if x in span:
            return -1
        span.update({y ^ x for y in span})
    if len({y ^ s for y in span for s in (0,z,u,z^u)}) != 2**dim:
        return -1
    return (z in span) + 2*(u in span) + 3*((z^u) in span) if not (
        z in span and u in span) else 4


def combined(i,j):
    i,j = sorted([i,j])
    if i == -1:
        return -1
    if i in (2,3) and j in (2,3):
        return 2 if i==j else 3
    if i==0 and j==4:
        return 1
    if i in (0,1) and j in (2,3):
        return i
    if i in (2,3) and j==4:
        return 4
    return -1


def get_subsets(cols):
    return [tuple(x for i,x in enumerate(cols) if (s>>i)&1)
            for s in range(1<<len(cols))]


def combine(a,b):
    weights = [0]*5
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            k = combined(i,j)
            if k>=0:
                weights[k] += x*y
    return tuple(weights)


def check_table(T):
    I,z,u,g,S = T
    for a,b,c in [(z,u,g),(z,g,u),(u,g,z)]:
        assert 8*(a+c)*(b+c)>=7*I*S
    # (2) with the radical cleared when the excess is positive.
    excess = I*S-z*u-u*g-g*z
    assert excess<=0 or excess**2*I*S<=4*(z*u*g)**2


def main():
    left = get_subsets(range(1,8))
    right = get_subsets([1,8,9,16,17,24,25])
    x = [label(a,1,2,3) for a in left]
    y = [label(b,1,8,3) for b in right]
    for i,a in enumerate(left):
        for j,b in enumerate(right):
            assert label(a+b,1,2^8,5) == combined(x[i],y[j])
    print("All",len(x)*len(y),"labeled ordinary-set products match their predicted class.")
    tables = Counter()
    for weights in product(range(3),repeat=7):
        T = [0]*5
        for a,k in zip(left,x):
            if k<0:
                continue
            mult = 1
            for v in a:
                mult *= weights[v-1]
            T[k] += mult
        if T[2]+T[3]>0:
            check_table(T)
            tables[tuple(T)] += 1
    print(sum(tables.values()),"spanning projections give",len(tables),"distinct tables.")
    n = 0
    for a,b in combinations_with_replacement(tables,2):
        check_table(combine(a,b))
        n += 1
    print(n,"unordered table pairs pass all three mark inequalities and the McBee bound.")


if __name__=="__main__":
    main()
