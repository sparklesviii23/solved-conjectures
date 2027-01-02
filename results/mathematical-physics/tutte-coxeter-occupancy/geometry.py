from itertools import product, permutations, combinations, combinations_with_replacement
from functools import lru_cache

arms = list(combinations_with_replacement(range(3),2))
sigs = list(combinations_with_replacement(range(6),3))
pairs = list(combinations(range(6),2))

def signature(m):
    def code(t):
        return arms.index(tuple(sorted(((t&3).bit_count(), ((t>>2)&3).bit_count()))))
    return tuple(sorted(code(m>>(4*i)) for i in range(3)))
def mask(sig):
    return sum(((1<<k)-1)<<(4*i+2*j) for i,a in enumerate(sig) for j,k in enumerate(arms[a]))
def permute():
    for perm in permutations(range(3)):
        for f in range(512):
            yield tuple(4*perm[i//4]+(((i%4)//2)^((f>>(6+i//4))&1))*2+((i%2)^((f>>(i//2))&1)) for i in range(12))
def bits(m):
    return [i for i in range(12) if (m>>i)&1]
@lru_cache(None)
def distance(chords):
    if not chords:
        return [[0 if i==j else 2 if i//2==j//2 else 4 if i//4==j//4 else 6 for j in range(12)] for i in range(12)]
    a,b=chords[-1]
    d=distance(chords[:-1])
    return [[min(d[i][j],d[i][a]+1+d[b][j],d[i][b]+1+d[a][j]) for j in range(12)] for i in range(12)]
def catalog():
    for sig in sigs:
        m=mask(sig)
        assert signature(m)==sig
        perms=[p for p in permute() if all((m>>p[i])&1 for i in bits(m))]
        allowed=[(a,b) for a,b in combinations(bits(m),2) if a//4!=b//4]
        trans={e: [tuple(sorted((p[e[0]],p[e[1]]))) for p in perms] for e in allowed}
        queue=[()]
        seen={()}
        for c in queue:
            yield m,c
            d=distance(c)
            used=[k for e in c for k in e]
            for a,b in allowed:
                if d[a][b]<6 or used.count(a)>=2 or used.count(b)>=2: continue
                new=tuple(sorted(c+((a,b),)))
                if new in seen: continue
                queue.append(new)
                seen.update(tuple(sorted(v)) for v in zip(*(trans[e] for e in new)))
        distance.cache_clear()
def saturated():
    # Build triples in lex order at each leaf, maintaining pair distances.
    def go(t,n,d):
        if len(t)==8:
            yield t; return
        i=next(i for i,k in enumerate(n) if k<2)
        for j,k in product(range(4,8),range(8,12)):
            tri=(i,j,k)
            if (t and tri<=t[-1]) or n[j]>=2 or n[k]>=2: continue
            if min(d[i][j],d[i][k],d[j][k])<5: continue
            dd=[min(d[y][i],d[y][j],d[y][k]) for y in range(12)]
            d2=[[min(d[a][b],dd[a]+dd[b]+2) for b in range(12)] for a in range(12)]
            yield from go(t+[tri],[k+int(a in tri) for a,k in enumerate(n)],d2)
    return list(go([],[0]*12,distance(())))
def sat_sigs():
    ts=saturated()
    assert len(ts)==64
    orbit={tuple(sorted(tuple(sorted(p[i] for i in tri)) for tri in ts[0])) for p in permute()}
    assert orbit=={tuple(t) for t in ts}
    ss=set()
    for t in ts:
        free={4095}
        for tri in t:
            free.update({f&~sum(1<<k for k in tri) for f in free})
        ss.update(signature(m) for m in free)
    assert len(ss)==13
    return sorted(ss)
if __name__=='__main__':
    print(sat_sigs())
    print(len(list(catalog())))
