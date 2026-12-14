#!/usr/bin/env python3
"""Replay the two-landing test. Coordinates are signed, untranslated in the exact solver."""
from functools import lru_cache
from collections import Counter
from random import Random

def run(p, samples=None):
    inv=pow(2,-1,p)
    count=Counter()
    @lru_cache(None)
    def pv(D,U,s):
        return any(not pv(D-{d},U-{(s-d)%p},(s-d)%p)
                   for d in D if (s-d)%p in U)
    def test(D,U,s):
        count["roots"]+=1
        for z in U:
            Y={(y-z)%p for y in U}
            if any((-d)%p in Y for d in D):continue
            x=(s-z)%p
            if x in D:continue
            A=Y-D-{0}
            for a in A:
                y=2*a%p
                d=(x-y)%p
                if y in D-{d} or y not in Y or d not in D or inv*a%p in (Y&D):continue
                if any((a-b)%p in D for b in A-{a,y}):continue
                C={c for c in (A|({d}&Y))-{a,y}
                   if (y-c)%p in D-{d}}
                if d in Y and any(c!=d for c in C) and (a-d)%p in D:continue
                if any((c-a)%p not in D-{d,(y-c)%p} for c in C):continue
                count["certificates"]+=1
                if C:count["nontrivial"]+=1
                count["largest_fan"]=max(len(C),count["largest_fan"])
                assert not pv(D-{d},U-{(z+y)%p},(z+y)%p)
                # Independently run every reply to the first landing.
                assert not y in D-{d}
                observed=set()
                for e in D-{d}:
                    c=(y-e)%p
                    if c not in Y-{y}:continue
                    assert c
                    if c in D-{d,e}:
                        count["direct"]+=1
                        continue
                    observed.add(c)
                    f=(c-a)%p
                    assert f in D-{d,e} and a in Y-{y,c}
                    for g in D-{d,e,f}:
                        b=(a-g)%p
                        if b in Y-{y,c,a}:
                            assert b in D-{d,e,f,g}
                            count["delayed"]+=1
                assert observed==C
    G=frozenset(range(1,p))
    if samples is None:
        Q={(G-{1},G-{p-1},p-1)}
        while Q:
            R=set()
            for D,Y,s in Q:
                test(D,Y,s)
                for d in D:
                    y=(s-d)%p
                    if y in Y:R.add((D-{d},Y-{y},y))
            Q=R
    else:
        r=Random(747+p)
        for _ in range(samples):
            D=Y=G
            s=0
            while True:
                if len(D)<=9:test(D,Y,s)
                es=[d for d in D if (s-d)%p in Y]
                if not es:break
                d=r.choice(es)
                s=(s-d)%p
                D,Y=D-{d},Y-{s}
    print(p,dict(sorted(count.items())),flush=True)
    pv.cache_clear()
def family(m):
    p=100*m+1
    while any(p%i==0 for i in range(2,int(p**.5)+1)):p+=2
    z=m-2
    H=[10*m+10+4*i for i in range(1,m+1)]
    F=[c-1 for c in H]
    D=set([2]+F+[(2-c)%p for c in H])
    Y=set([0,1,2]+H+F[:-2])
    assert len(D)==len(Y)==2*m+1 and 4 not in Y and not D&{(-y)%p for y in Y}
    assert sum(D)%p==(4+z)%p and not 0 in {(y+z)%p for y in Y}
    def edges(x):
        return {y for y in Y if (x-y)%p in D}
    assert edges(4)=={2}
    assert edges(2)==set(H)|{0}
    for c in H:assert edges(c)=={1}
    assert edges(1)==set(F[:-2])
    for f in F[:-2]:assert edges(f)=={0}
    return m*(m-2)-(m-2)
if __name__=='__main__':
    print('Family second replies:',sum(family(m) for m in range(4,150)))
    for p in (7,11,13):run(p)
    for p in (17,23,31):run(p,5000)
