"""Replay the bare-site strengthening; no search and no external dependencies.
Run python3 bermond_full_04_onehole.py (do not disable asserts).
"""
from collections import Counter
from random import Random
from math import gcd


def ranks(X, x, Z, signs):
    k = len(X)
    assert k >= 3 and len(x) == k and len(Z) == k-1 == len(signs)
    B, R, C = [], [], []
    for i in range(k):
        B.extend(('h', i, u) for u in range(len(X[i])))
        B.extend(('x', i, u) for u in range(x[i]))
        if i == k-1:
            break
        C.append(sum(Z[i]))
        R.append(len(B)+(C[i] if signs[i] < 0 else 0))
        L = [('Z', i)]
        for t,c in enumerate(Z[i]):
            L.extend(('c', i, t, u) for u in range(c))
        B.extend(L if signs[i] > 0 else L[::-1])
    return B, R, C


def replay(X, x, Z, z, B, A):
    """Generate the abstract tree again and check the two color orderings."""
    k = len(X)
    A0, B0, edges = set(), set(), []
    def edge(a,b):
        A0.add(a); B0.add(b); edges.append((a,b))
    for i in range(k):
        if i:
            edge(('X',i),('Z',i-1))
        if i+1<k:
            edge(('X',i),('Z',i))
        for t,c in enumerate(X[i]):
            edge(('X',i),('h',i,t))
            for u in range(c):
                edge(('l',i,t,u),('h',i,t))
        for u in range(x[i]):
            edge(('X',i),('x',i,u))
        if i+1<k:
            for t,c in enumerate(Z[i]):
                edge(('H',i,t),('Z',i))
                for u in range(c):
                    edge(('H',i,t),('c',i,t,u))
            for u in range(z[i]):
                edge(('z',i,u),('Z',i))
    assert len(A)==len(A0) and set(A)==A0
    assert len(B)==len(B0) and set(B)==B0
    n = len(A)+len(B)
    assert len(edges) == n-1
    labels = dict(zip(A+B[::-1],range(n)))
    assert set(labels.values()) == set(range(n))
    assert {labels[b]-labels[a] for a,b in edges} == set(range(1,n))
    return n-1



def charged(b,a):
    assert b>=2 and a
    if a<0:
        W=[b]*(b-a)
        W[-a]=a
    else:
        h=(a+b-1)//b;u=h*b-a;W=[b]*(h*b+u)
        for i in range(h):
            W[i*b]=0
        W[u or 1]=a
        for i in range(1,h):
            W[(u or 1)+i*b]=0
    assert len(W)<=abs(a)+2*b
    assert sorted(list(range(1,b))+[i+v for i,v in enumerate(W)])==list(range(len(W)))+list(range(len(W)+1,len(W)+b))
    return W


def packet(d,a):
    if a>0:
        return [a]+[-1]*a
    a=-a;r=d+1;h=(a+r-1)//r;s=h*r-a
    W=[-1]*(h*r+s+1)
    if s<r-1:
        for i in range(h):
            W[i*r]=W[i*r+s+1]=d
        W[h*r]=-a
    else:
        for i in range(h+1):
            W[i*r]=d
        for i in range(h-1):
            W[i*r+1]=d
        W[a]=-a
    assert sorted(i+u for i,u in enumerate(W))==list(range(len(W)))
    return W


def run(X,x,Z,j,extras,rng):
    k=len(X)
    assert not X[j+1] and not x[j+1] and 0<=j<=k-4
    signs=[1]*(k-2)+[-1]
    B,R,C=ranks(X,x,Z,signs)
    assert R[j+1]-R[j]==1+C[j]
    parent={v:i for i,v in enumerate(B)}
    z=[0 for i in Z]
    def donor(i):
        z[i]+=1
        return 'z',i,z[i]-1
    A=[]
    Xleaves=[(('l',i,t,u),parent['h',i,t]) for i,h in enumerate(X)
             for t,c in enumerate(h) for u in range(c)]
    rng.shuffle(Xleaves)
    for i,H in enumerate(Z):
        A.append(('X',i))
        l=i+signs[i]
        b=signs[i]*(R[l]-R[i])
        assert b>C[i]
        r=len(H)*b
        slots=[None]*r
        def add(v,h):
            assert slots[v] is None
            slots[v]=h
        m=0
        for t,c in enumerate(H,1):
            add(r-b*t,('H',i,t-1))
            for y in range(m+1,m+c+1):
                for v in range(r-b*t+y,r,b):
                    add(v,donor(l))
            m+=c
        slots=[u if u else donor(i) for u in slots]
        if i==j and b>=2:
            for u,P in Xleaves:
                W=charged(b,P-R[i])
                q=W.index(P-R[i])
                for v,d in enumerate(W):
                    slots.append(u if v==q else donor(l) if d else donor(i))
        elif C[j]==0 and i==max(1,j):
            q=j+(i==j)
            t=i+(1 if q<i else -1)
            sign=R[i]-R[q];d=sign*(R[t]-R[i])
            assert d>0 and abs(sign)==1
            T=[]
            for u,P in Xleaves:
                W=packet(d,sign*(P-R[i]))
                w=W.index(sign*(P-R[i]))
                V=[u if v==w else donor(t) if p==d else donor(q) for v,p in enumerate(W)]
                T.extend(V if sign==1 else V[::-1])
            slots=T+slots
        slots=[donor(i) for _ in range(extras[i])]+slots
        A.extend(slots if signs[i]==1 else slots[::-1])
    A.append(('X',k-1))
    assert sum(z)-sum(extras)<=(len(B)-1)*(sum(map(len,Z))+3*sum(map(sum,X)))
    return replay(X,x,Z,z,B,A)


if __name__=="__main__":
    rng=Random(97142)
    for b in range(2,50):
        for a in range(-280,281):
            if a:
                charged(b,a)
                packet(b-1,a)
    count=[0,0];edges=[0,0]
    for it in range(3500):
        k=rng.randrange(4,12)
        j=rng.randrange(k-3)
        X=[[rng.randrange(1,7) for _ in range(rng.randrange(4))] for _ in range(k)]
        Z=[[rng.randrange(1,6) for _ in range(rng.randrange(5))] for _ in range(k-1)]
        x=[rng.randrange(4) for _ in range(k)]
        x[j+1]=0;X[j+1]=[]
        if it%2==0:
            Z[j]=[]
        elif not Z[j]:
            Z[j]=[rng.randrange(1,8)]
        e=run(X,x,Z,j,[rng.randrange(4) for _ in Z],rng)
        count[it%2]+=1;edges[it%2]+=e
    print(count,edges,sum(edges))
