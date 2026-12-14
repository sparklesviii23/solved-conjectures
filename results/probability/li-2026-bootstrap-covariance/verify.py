"""Compare pairing coefficients to direct expansion in independent scalar Gaussians."""
from itertools import product
from math import prod
from collections import Counter


def pairs(slots):
    if not slots:
        yield ()
        return
    for i in range(1,len(slots)):
        for rest in pairs(slots[1:i]+slots[i+1:]):
            yield ((slots[0],slots[i]),)+rest


def components(d, tau):
    groups = list(range(d))
    for i,j in tau:
        a,b = groups[i//2],groups[j//2]
        groups = [a if u==b else u for u in groups]
    return len(set(groups))


def moment(k):
    return 0 if k%2 else prod(range(1,k,2))


# Compare unnormalized sums for a diagonal population covariance I_2.
# The list of slots specifies a monomial of sample covariance entries.
for d in range(1,6):
    terms = [(t,components(d,t)) for t in pairs(tuple(range(2*d)))]
    assert sum(c==d for _,c in terms)==1
    checks = 0
    for n in (1,2,3):
        assert sum(n**c for _,c in terms)==prod(n+2*i for i in range(d))
        for slots in product((0,1), repeat=2*d):
            if sum(slots)%2:
                continue
            rhs = sum(n**c for t,c in terms if all(slots[i]==slots[j] for i,j in t))
            lhs = 0
            for index in product(range(n),repeat=d):
                counts = Counter((index[i//2],v) for i,v in enumerate(slots))
                lhs += prod(moment(k) for k in counts.values())
            assert lhs == rhs
            checks += 1
    print("degree",d,len(terms),"pairings,",checks,"mixed moment checks")
