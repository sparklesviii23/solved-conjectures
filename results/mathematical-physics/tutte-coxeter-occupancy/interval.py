"""Exact verifier for Tutte-Coxeter occupancy on [1,4]. Python 3.10+."""
from itertools import product, permutations, combinations, combinations_with_replacement
from functools import cache
from pathlib import Path
from math import comb
from collections import Counter
import json

from geometry import arms, pairs, sigs, signature, catalog, mask, sat_sigs
from contacts import get_triples, completions
from check import add, scale, mul, inner

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def tc():
    pairs6=list(combinations(range(6),2))
    match=[sum(1<<j for j in c) for c in combinations(range(15),3)
           if len({k for j in c for k in pairs6[j]})==6]
    assert len(match)==15
    Z=[0]*16
    for m in range(1<<15):
        u=sum(not m&t for t in match)
        for k in range(u+1):
            Z[k+m.bit_count()]+=comb(u,k)
    assert sum(Z)==476187
    return Z

def weight_table():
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
    def sparse(m,c):
        a=w(m,c)
        assert min(a)>=0 and sum(a)<=4096
        return [(i,x) for i,x in enumerate(a) if x]
    empty=[sparse(mask(s),()) for s in sigs]
    chords=[(lookup[m],sparse(m,c)) for m,c in catalog() if c]
    assert len(chords)==5139
    return empty,chords

def contact_table():
    # A row (k,s) means x^k times the chordless raw slack of signature s.
    configs=get_triples()
    assert [sum(len(t)==r for t,_,_ in configs) for r in range(9)]==[1,1,5,8,20,7,4,1,1]
    result=[]
    bm=lambda e:sum(1<<k for k in e)
    lookup=[sigs.index(signature(m)) for m in range(4096)]
    for t,ds,d in configs:
        if not 5<=len(t)<=7:continue
        L=sum(1<<i for i in range(12) if ds[i]<2)
        tri=[(4095,0)]
        for e in t:tri += [(s&~bm(e),k+1) for s,k in tri]
        def row(m):
            return list(Counter((k,lookup[s&~m]) for s,k in tri).items())
        h={0:row(0)}
        S=L
        while S:
            h[S]=row(S)
            S=(S-1)&L
        patterns=[[(bm(e),len(e)) for e in c] for c in completions(ds,d)]
        result.append((len(t),h,patterns))
    return result

rest=list(combinations_with_replacement(range(6),2))
size=[sum(a) for a in arms]
def fits(i,j,k=4):
    return arms[i][0]<=arms[j][0] and arms[i][1]<=arms[j][1] and size[j]-size[i]<=k

def transfer(data):
    # A[s][d] is the signed aggregate correction at signature s times U^d.
    # U=2x+x^2, so the actual correction is the sum of those five terms.
    g={}
    for i,j,b,c,v in data:
        assert all(type(u) is int for u in (i,j,b,c,v))
        assert 0<=i<j<6 and fits(i,j) and (b,c) in rest and v>=0
        assert (i,j,b,c) not in g
        g[i,j,b,c]=v
    A=[[0]*5 for _ in sigs]
    index=lambda i,bc:sigs.index(tuple(sorted((i,)+bc)))
    for i,j in combinations(range(6),2):
        if not fits(i,j):continue
        count=sum(comb(arms[j][0],a)*comb(arms[j][1],b)
                  for a,b in set(permutations(arms[i])))
        d=size[j]-size[i]
        for bc in rest:
            q=index(i,bc)
            A[q][0]+=sigs[q].count(i)*g.get((i,j,*bc),0)
        for bc2 in rest:
            q=index(j,bc2)
            v=max(g.get((i,j,*bc),0) for bc in rest
                  if any(fits(bc[0],r,2*d) and fits(bc[1],s,2*d)
                         for r,s in permutations(bc2)))
            A[q][d]-=sigs[q].count(j)*count*v
    return A

def powers(p,n):
    t=[[1]]
    for _ in range(n):
        t.append(mul(p,t[-1]))
    return t

def matmul(weights,v):
    return add(*(scale(a,v[i]) for i,a in weights))

def point(entry):
    k,phi,data=entry
    assert type(k) is int and len(phi)==15 and all(type(a) is int for a in phi)
    return k,phi,transfer(data)

def make_basis():
    return [[inner(s,[[int(i==j)] for j in range(17)])
             for i in range(17)] for s in sigs]

def transformed(left,right,Z,basis):
    # x=P/Q and t in [0,infinity]. Clear Q^16 for inner terms.
    a,pa,ga=left
    b,pb,gb=right
    P=[a,b]; Q=[512,512]; R=add(P,Q)
    p,q,r=powers(P,16),powers(Q,16),powers(R,8)
    base=(512+a)**8*(512+b)**8
    E=scale(10**14*base,mul([1,1],q[8]))
    def interpolate(i,j,k):
        lin=[i*(base//(512+a)**k), j*(base//(512+b)**k)]
        return scale(512**k,mul(lin,mul(r[k],q[8-k])))
    U=powers(mul(P,add(P,scale(2,Q))),4)
    T=[scale(c,mul(p[i],q[15-i])) for i,c in enumerate(Z)]
    B=scale(30,add(*T))
    A=add(*(scale(i,row) for i,row in enumerate(T)))
    params=[mul(A,E),mul(B,E)]+[mul(B,interpolate(i,j,2)) for i,j in zip(pa,pb)]
    factors=[mul(p[i],q[16-i]) for i in range(17)]
    raw=[]
    for block in basis:
        raw.append(add(*(mul(v,add(*(scale(c,factors[k]) for k,c in enumerate(t) if c)))
                         for t,v in zip(block,params) if any(t))))
    costs=[mul(B,mul(U[d],q[16-2*d])) for d in range(5)]
    corr=[add(*(mul(costs[d],interpolate(i,j,8))
                for d,(i,j) in enumerate(zip(aa,bb)))) for aa,bb in zip(ga,gb)]
    return raw,corr,p,q,r

# Pack vectors of polynomial coefficients in a large integer only for linear
# combinations. Select a radix using the maximum absolute coefficient and a
# proven upper bound on the sum of the combination weights.
def packer(rows,weight_bound):
    n=len(rows[0])
    assert all(len(p)==n for p in rows)
    cap=max(max(map(abs,p)) for p in rows)*weight_bound+1
    bits=cap.bit_length()+1
    unit=sum(1<<(bits*i) for i in range(n))
    high=unit<<(bits-1)
    def pack(row):
        return sum(c<<(j*bits) for j,c in enumerate(row))
    def positive(y):
        return y>=unit and not ((y-unit)&high)
    return pack,positive

def test(left,right,inputs):
    Z,basis,empty,chords,contacts=inputs
    raw,corr,p,q,r=transformed(left,right,Z,basis)
    pack,positive=packer(raw+corr,4097)
    hh=list(map(pack,raw)); cc=list(map(pack,corr))
    for j,(s,w) in enumerate(chords):
        if not positive(cc[s]+sum(c*hh[i] for i,c in w)):
            return ('chord',j)
    h=[matmul(w,raw) for w in empty]
    view=[add(a,b) for a,b in zip(h,corr)]
    for i,v in enumerate(view[:-1]):
        if min(v)<=0:return ('chordless',sigs[i])
    v0,v1,v2=[view[sigs.index(s)] for s in ((5,5,5),(4,5,5),(4,4,5))]
    F=mul(v0,r[2])
    if min(add(F,scale(12,mul(v1,mul(p[1],q[1])))))<=0:return ('single',)
    if min(add(F,scale(6,mul(v2,mul(p[1],r[1])))))<=0:return ('double',)
    for t in (5,6,7):
        factors=[mul(p[k],q[t-k]) for k in range(t+1)]
        rows={(k,s):mul(v,f) for s,v in enumerate(h) for k,f in enumerate(factors)}
        pack,positive=packer(list(rows.values()),2**t)
        vals={key:pack(v) for key,v in rows.items()}
        for count,hm,patterns in contacts:
            if count!=t:continue
            for m,row in hm.items():
                if m and not positive(sum(c*vals[key] for key,c in row)):
                    return ('triples',t,m)
            @cache
            def insert(m,u):
                a=matmul(hm[m],rows)
                return mul(a,[r[2],mul(p[1],q[1]),mul(p[1],r[1])][u])
            for ds in patterns:
                if min(add(insert(0,0),*(insert(m,u) for m,u in ds)))<=0:
                    return ('completion',t,ds)
    return None

def inputs():
    sat_sigs()
    return tc(),make_basis(),*weight_table(),contact_table()

def main():
    data=json.loads(Path(__file__).with_name('interval.json').read_text())
    knots=[point(entry) for entry in data]
    assert knots[0][0]==512 and knots[-1][0]==2048
    inp=inputs()
    print("5195 views and 48 triple patterns generated", flush=True)
    stats=inp[-1]
    print(sum(len(h)-1 for _,h,_ in stats),"nonempty masks and",
          sum(len(z) for _,_,z in stats),"contact completions")
    for left,right in zip(knots,knots[1:]):
        assert left[0]<right[0]
        bad=test(left,right,inp)
        assert bad is None,(left[0],right[0],bad)
        print("Strict signs verified on",left[0], "to",right[0],"in units of 1/512",flush=True)
    print("All checks passed on [1,4].")

if __name__=="__main__":
    main()
