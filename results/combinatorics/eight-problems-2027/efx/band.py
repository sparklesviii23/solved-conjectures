"""Finite audit of the two integer-price constructions in band.md.

Integer rows scaled so that a B is worth 4. Search every weak improvement
of each constructed profile, checking EFX on the original and on every strict Pareto improvement.
"""
from collections import Counter
from itertools import product
from random import Random


def build(b, c, k, m, p, extended=False, w=0):
    n = len(b)
    a = p-1
    H = [i for i in range(n) if b[i] >= 4*p] if extended else []
    L = [i for i in range(n) if i not in H]
    K, l = divmod(k*p+m+1, n)
    q = K//p
    r = k-q*len(H)-w
    d = [4*p-x for x in b]
    e = [4-x for x in c]
    rich = sorted(L, key=d.__getitem__)
    if extended:
        if K<p or any(e[i]==0 for i in H) or w>min(l,len(H)) or w and (K+1)%p:
            return
        if not (0<=r<len(L)) or r>sum(d[i]<4 for i in L):
            return
        method = 'extended'
    else:
        if k>=n or not (d[rich[k-1]]<4 and d[rich[k]]>0):
            return
        T, s = divmod(m+k*a, n)
        if T<a or T>=2*a and min(d)<=0:
            return
        if s<n-k:
            K, l = T, s+k+1
        method = 'capped' if T<2*a else 'band'
    x = [0]*n
    for i in H:
        x[i]=q+(i in H[:w])
    prices = [K+(i in H[:w]) for i in range(n)]
    chosen = rich[:r]
    if l-w>r:
        high = chosen+[rich[r]]
        h = rich[r]
        high += [i for i in range(n) if i not in H[:w]+high][:l-w-len(high)]
        branch = 'loose'
    elif method=='capped':
        h = chosen[0]
        high = chosen[:l-w]
        branch = 'capped'
    else:
        strict = [i for i in L if e[i]<d[i]]
        tied = [i for i in L if e[i]==d[i]]
        if strict or tied or l==w:
            h = max(strict or tied or L, key=d.__getitem__)
            chosen = [i for i in rich if i!=h][:r]
            branch = 'separate' if strict else 'tie' if tied else 'level'
        else:
            h = min(L, key=lambda i:d[i]+e[i])
            chosen = [h]+[i for i in rich if i!=h][:r-1]
            branch = 'joint'
        high = chosen[:l-w]
    for i in high:
        prices[i]+=1
    for i in chosen:
        x[i]=1
    bundles=[(x[i],prices[i]-p*x[i]-(i==h),int(i==h)) for i in range(n)]
    assert min(min(f) for f in bundles)>=0
    assert tuple(map(sum,zip(*bundles)))==(k,m,1)
    return method+' '+branch,bundles


def audit(b,c,k,m,bundles):
    n=len(b)
    def val(i,j):
        x,y,z=j
        return x*b[i]+4*y+c[i]*z
    U=[val(i,bundles[i]) for i in range(n)]
    choices=[[(x,y,z) for x,y,z in product(range(k+1),range(m+1),range(2))
              if val(i,(x,y,z))>=U[i]] for i in range(n-1)]
    checked=0
    def visit(i,k,m,g,path):
        nonlocal checked
        if i<n-1:
            for x,y,z in choices[i]:
                if x<=k and y<=m and z<=g:
                    visit(i+1,k-x,m-y,g-z,path+[(x,y,z)])
            return
        if val(i,(k,m,g))<U[i]:
            return
        path=path+[(k,m,g)]
        checked+=1
        if path!=bundles and all(val(j,path[j])==U[j] for j in range(n)):
            return  # the tie cases only exclude a strict Pareto improvement
        for j in range(n):
            for packet in path:
                least=min(cost for v,cost in zip(packet,(b[j],4,c[j])) if v)
                assert val(j,path[j])>=val(j,packet)-least,(b,c,bundles,path,j)
    visit(0,k,m,1,[])
    assert checked
    return checked


def main():
    gen=Random(127868)
    counts=Counter()
    checks=0
    for _ in range(32000):
        n = gen.choice([3,3,4])
        p = gen.choice([2,2,3,4])
        k,m = gen.randrange(1,7),gen.randrange(1,11)
        b=[gen.choice([gen.randrange(1,29),4*p-gen.randrange(-1,4)]) for _ in range(n)]
        c=[gen.randrange(1,5) for _ in range(n)]
        for ext,w in [(False,0),(True,0),(True,1),(True,2)]:
            result = build(b,c,k,m,p,ext,w)
            if result:
                branch,packets=result
                counts[branch]+=1
                checks+=audit(b,c,k,m,packets)
    print(sorted(counts.items()))
    print(sum(counts.values()),'constructions,',checks,'weak improvements including identity')


if __name__=='__main__':
    main()
