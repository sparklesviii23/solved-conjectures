"""Exact verifier for the closed interval [1,539/500]. Python 3.10+."""
from geometry import (arms, pairs, sigs, signature, catalog, mask, sat_sigs)
from itertools import product, combinations
from functools import cache
from pathlib import Path
from math import comb
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def add(*polys):
    t = [0]*max(map(len,polys))
    for p in polys:
        for i,v in enumerate(p):
            t[i] += v
    return t

def scale(a,p):
    return [a*v for v in p]

def mul(p,q):
    t = [0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            t[i+j] += a*b
    return t

def verify_tc(A,B):
    pairs6=list(combinations(range(6),2))
    match=[sum(1<<j for j in c) for c in combinations(range(15),3)
           if len({k for j in c for k in pairs6[j]})==6]
    assert len(match)==15
    Z=[0]*31
    for m in range(1<<15):
        u=sum(not m&t for t in match)
        for k in range(u+1):
            Z[k+m.bit_count()]+=comb(u,k)
    assert sum(Z)==476187
    M=[j*c for j,c in enumerate(Z)]
    assert scale(30,mul(Z,A))==mul(M,B)

def inner(sig,V):
    # Fixed occupied leaf set, grouped by the six parent spins.
    A,B=V[:2]
    h=[0]*(len(A)+16)
    k=sum(sum(arms[a]) for a in sig)
    b=[arms[a].count(0) for a in sig]
    for occ in product(*[range(i+1) for i in b]):
        deg=k+sum(occ)
        mult=comb(b[0],occ[0])*comb(b[1],occ[1])*comb(b[2],occ[2])
        h=add(h,[0]*(deg+1)+scale(3*mult,add(A,scale(-1,B))))
        for t in range(occ.count(0)+1):
            h=add(h,[0]*(deg+t)+scale(3*mult*comb(occ.count(0),t),A))
        for i in range(3):
            if occ[i]: continue
            r=arms.index(tuple(sorted(occ[:i]+occ[i+1:])))
            s=sig[i]
            if r==s: continue
            phi=V[2+pairs.index(tuple(sorted((r,s))))]
            h=add(h,[0]*deg+scale(mult*(1 if r<s else -1),phi))
    assert len(h)==len(A)+16
    return h

def penalty(m,c):
    # Positive coefficient for type 11, negative capacity bound for 22.
    used=[i for e in c for i in e]
    def f(i):
        return ([0,2,1],[0,1,0],[0,0,0])[used.count(i)]
    D=[signature(m).count(3),0,0,0,0]
    for i in (0,4,8):
        if (m>>i)&15 == 15:
            D=add(D,scale(-1,mul(add(f(i),f(i+1)),add(f(i+2),f(i+3)))))
    return tuple(D)

@cache
def transform(L):
    # Row i is (500+539t)^i (500+500t)^(L-i)
    row=[500**L*comb(L,k) for k in range(L+1)]
    out=[row]
    for _ in range(L):
        q=[]
        for a in row:
            assert a%500==0
            q.append(a//500-(q[-1] if q else 0))
        assert not q.pop()
        row=mul(q,[500,539])
        out.append(row)
    return out

def bern(p):
    return add(*(scale(a,row) for a,row in zip(p,transform(len(p)-1))))

def main():
    V=json.loads(Path(__file__).with_name('dual.json').read_text())
    assert len(V)==18 and len(set(map(len,V)))==1
    assert all(type(v) is int for p in V for v in p)
    A,B,g=V[0],V[1],V[-1]
    verify_tc(A,B)
    assert min(bern(B))>0 and min(bern(g))>=0
    print("Tutte-Coxeter identity and signs passed",flush=True)
    views=list(catalog())
    assert len(views)==5195
    lookup=[sigs.index(signature(m)) for m in range(4096)]
    @cache
    def w(m,c):
        if not c:
            a=[0]*56
            t=m
            while t:
                a[lookup[t]]+=1
                t=(t-1)&m
            a[0]+=1
            return a
        i,j=c[-1]
        a=m&~(1<<i)
        b=m&~(1<<j)
        return add(w(a,c[:-1]),w(b,c[:-1]),scale(-1,w(a&b,c[:-1])))
    h=[inner(s,V) for s in sigs]
    def lin(weights,v):
        return add(*(scale(a,row) for a,row in zip(weights,v) if a))
    def raw(s):
        return lin(w(mask(s),()),h)
    for s in sat_sigs():
        assert not any(raw(s))
    print("64 saturated completions and 13 zero identities passed",flush=True)
    hb=list(map(bern,h))
    @cache
    def corr(d):
        return bern(mul(g,d)+[0]*12)
    zeros=0
    for m,c in views:
        if m==4095 and not c: continue
        result=add(lin(w(m,c),hb),corr(penalty(m,c)))
        assert min(result)>=0,(m,c,result[0],result[-1])
        if m==4095: assert min(result)>0
        zeros+=int(not any(result))
    print("5194 view inequalities passed, identically zero:",zeros)
    def val(*s):
        return add(raw(s),mul(g,penalty(mask(s),())))
    r0,r1,r2=val(5,5,5),val(4,5,5),val(4,4,5)
    assert not any(add(r0,scale(3,mul(g,[0,0,16,16,4]))))
    # Exact obstruction to extending this particular certificate unchanged.
    obstruction=val(0,0,5)
    assert sum(c*1079**i*1000**(len(obstruction)-1-i)
               for i,c in enumerate(obstruction)) < 0
    print("At 1.079 the chordless (0,0,5) local slack is strictly negative.")
    for a,b,q in [(3,0,None),(0,2,None),(1,1,2),(1,1,3)]:
        test=add(mul([1,2,1],r0),mul([0,a],r1),mul([0,b,b],r2))
        if q:
            test=add(test,mul([0,0,6],val(q,4,4)))
        assert min(bern(test))>0,(a,b,q)
    print("Four strict repayment inequalities passed. Verified [1, 539/500].")

if __name__=="__main__":
    main()
