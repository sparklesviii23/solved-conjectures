"""Replay exclusion by chains; no search and no external dependencies.
Run python3 bermond_full_04_exclusion.py (do not disable asserts).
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



def schedule(b,U,delta,requests):
    """Euler decomposition and legal-order witness, then independent replay."""
    W=set(U); target={(u+delta)%b for u in W}
    assert 0<len(U)<b and 0 not in U
    chain=[t for t,(a,_) in enumerate(requests) if a%b]
    other=[t for t,(a,_) in enumerate(requests) if a%b==0]
    r=[]
    if not chain:
        assert W==target
        return [(t,None) for t in other]
    if W!=target:
        x,=W-target
    else:
        t,x=next((t,u) for t in chain for u in W if (u+requests[t][0])%b not in W)
        chain.remove(t);chain.insert(0,t)
    edges={}; verts=[x]
    arcs=[];pieces=[]
    for t in chain:
        y=(x+requests[t][0])%b
        edges[t]=x,y
        arcs.append(t)
        if y in verts:
            u=verts.index(y)
            pieces.append((set(verts[u:]),arcs[u:]))
            verts=verts[:u+1];arcs=arcs[:u]
        else:
            verts.append(y)
        x=y
    if W==target:
        root=next(i for i,(s,L) in enumerate(pieces) if chain[0] in L)
    else:
        assert arcs and x in target-W
        root=len(pieces);pieces.append((set(verts),arcs))
    tree=[[] for _ in pieces]
    todo=[root]; unconnected=set(range(len(pieces)))-{root}
    for parent in todo:
        for child in sorted(unconnected):
            if pieces[parent][0] & pieces[child][0]:
                unconnected.remove(child);tree[parent].append(child);todo.append(child)
    assert not unconnected
    def emit(i):
        todo=list(pieces[i][1]);kids=list(tree[i])
        while True:
            for j in kids[:]:
                s=pieces[j][0]
                if W & s and s-W:
                    u=W.copy()
                    emit(j)
                    assert W==u
                    kids.remove(j)
            if not todo:
                assert not kids
                return
            t=next(t for t in todo if edges[t][0] in W and edges[t][1] not in W)
            todo.remove(t)
            x,y=edges[t];W.remove(x);W.add(y)
            r.append((t,x))
    emit(root)
    assert W==target and sorted(t for t,_ in r)==sorted(chain)
    return r+[(t,None) for t in other]


def moves(b,U,delta,requests):
    """Return owner/slot records: 'n' native, 'd' donor, tuples X-leaves."""
    W=set(U); A=[]
    for t,i in schedule(b,U,delta,requests):
        a,owner=requests[t]
        assert a
        if i is None:
            assert a%b==0
            i=min(W if a>0 else set(range(b))-W)
        j=(i+a)%b
        n=(i+a-j)//b
        L=1+abs(n)
        assert L*b<=abs(a)+2*b
        output=set(W)
        for h in range(L):
            for s in range(b):
                q=h*b+s
                if s==i and h==max(0,-n):
                    kind=owner;d=a
                else:
                    if i==j==s:
                        active=(n<0 and h<-n) or (n>0 and h==n)
                    elif i==s:
                        active=h<max(0,-n)
                    elif j==s:
                        active=h>=max(0,n)
                    else:
                        active=s in W
                    kind='d' if active else 'n';d=b if active else 0
                A.append(kind)
                assert q+d not in output
                output.add(q+d)
        if i!=j:
            assert i in W and j not in W
            W.remove(i);W.add(j)
        assert output==set(range(L*b))|{L*b+x for x in W}
    assert W=={(x+delta)%b for x in U}
    A.extend('d' if i in W else 'n' for i in range(delta))
    return A


def active_set(C,b,S):
    d=gcd(C,b)
    if S%d:
        return None
    delta=next(i for i in range(b) if (C*i-S)%b==0)
    if not delta:
        return set(range(1,C+1)),0
    e=b//gcd(delta,b)
    q,s=divmod(C,e)
    assert s>0
    U={(i*delta)%b for i in range(1,s+1)}
    for r in range(1,q+1):
        U.update((r+i*delta)%b for i in range(e))
    assert len(U)==C and 0 not in U
    return U,delta


def actual(X,x,Z,j,extra,rng):
    k=len(X); signs=[1]*(k-2)+[-1]
    B,R,C=ranks(X,x,Z,signs)
    b=R[j+1]-R[j]
    radius=R[j]
    m=b-C[j]-1
    assert C[j]>0 and m==len(X[j+1])+x[j+1]
    owners=B[radius+C[j]+1:radius+b]
    markers=B[radius+1:radius+1+C[j]]
    P={v:i for i,v in enumerate(B)}
    outer=sum((P['h',h,t]-radius)*c for h,G in enumerate(X) for t,c in enumerate(G) if h!=j+1)%b
    if X[j+1]:
        if not outer:
            return None
        K=sum(i*c for i,c in enumerate(X[j+1],1))
        sign=1 if (C[j]-K)%b else -1
        delta=outer*pow(C[j]-sign*K,-1,b)%b
        V=[(sign*i*delta)%b for i in range(1,m+1)]
        U=set(range(1,b))-set(V)
    else:
        q=active_set(C[j],b,outer)
        if not q:
            return None
        U,delta=q
        V=list(set(range(1,b))-U)
    assert len(U)==C[j] and len(V)==m
    for u,v in zip(sorted(U),markers):
        B[radius+u]=v
    for u,v in zip(V,owners):
        B[radius+u]=v
    P={v:i for i,v in enumerate(B)}
    requests=[(P['h',h,t]-radius,('l',h,t,u)) for h,G in enumerate(X)
              for t,c in enumerate(G) for u in range(c)]
    rng.shuffle(requests)
    slots=moves(b,U,delta,requests)
    z=[0]*len(Z)
    def L(i):
        z[i]+=1
        return 'z',i,z[i]-1
    A=[]
    for h,H in enumerate(Z):
        A.append(('X',h))
        d=h+signs[h]
        step=signs[h]*(R[d]-R[h])
        count=step*len(H)
        Q=[None]*count
        def put(u,t):
            assert Q[u] is None
            Q[u]=t
        for i,c in enumerate(H):
            p=count-step*(i+1)
            put(p,('H',h,i))
            for u in range(c):
                off=signs[h]*(P['c',h,i,u]-R[h])
                assert 0<off<step
                for y in range(p+off,count,step):
                    put(y,L(d))
        rows=[L(h) for _ in range(extra[h])]+[v or L(h) for v in Q]
        if h==j:
            rows.extend(L(h) if t=='n' else L(d) if t=='d' else t for t in slots)
        A.extend(rows if signs[h]>0 else reversed(rows))
    A.append(('X',k-1))
    assert sum(z)-sum(extra)<=(len(B)-1)*(sum(map(len,Z))+3*len(requests)+1)
    return replay(X,x,Z,z,B,A)


if __name__=='__main__':
    rng=Random(138051)
    steps=trials=0
    for b in range(2,24):
        for C in range(1,b):
            for _ in range(24):
                req=[(rng.choice((-1,1))*rng.randrange(1,b*4+1),i)
                     for i in range(rng.randrange(1,32))]
                p=active_set(C,b,sum(a for a,_ in req))
                if p:
                    U,delta=p
                    moves(b,U,delta,req)
                    steps+=len(req);trials+=1
    print('moves',trials,steps)
    stats=[[0,0],[0,0]]
    for kind in range(2):
        for it in range(1700):
            k=rng.randrange(4,10)
            X=[[rng.randrange(1,7) for _ in range(rng.randrange(3))] for _ in range(k)]
            x=[rng.randrange(3) for _ in range(k)]
            Z=[[rng.randrange(1,6) for _ in range(rng.randrange(4))] for _ in range(k-1)]
            j=rng.randrange(k-3)
            if not Z[j]:
                Z[j]=[rng.randrange(1,8)]
            if kind==0:
                X[j+1]=[]
            else:
                X[j+1]=[rng.randrange(1,9) for _ in range(rng.randrange(1,5))]
                c=sum(Z[j])+len(X[j+1])+1
                x[j+1]=min(p for p in (3,5,7,11,13,17,19,23,29) if p>=c)-c
            n=actual(X,x,Z,j,[rng.randrange(5) for _ in Z],rng)
            if n is not None:
                stats[kind][0]+=1;stats[kind][1]+=n
    print('profiles / edges',stats)
