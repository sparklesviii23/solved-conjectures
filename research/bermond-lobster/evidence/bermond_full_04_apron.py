"""Replay the three constructions; no search and no external dependencies.
Run python3 bermond_full_04_apron.py (do not disable asserts).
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


def pad(steps):
    """§5. Output an ordered list of shifts, adding some zero shifts."""
    if not steps:
        return []
    L = max(map(abs,steps))
    assert sum(steps)==0 and 0 not in steps
    C, out = Counter(steps), []
    for a in range(1,L+1):
        for b in range(1,L+1):
            n = min(C[a]//b,C[-b]//a)
            out.extend(([a]*b+[-b]*a)*n)
            C[a]-=b*n; C[-b]-=a*n
    # Simple first-return subcycles suffice; minimality is not needed.
    remaining = list(C.elements())
    while remaining:
        x, seen = 0, {}
        for j,d in enumerate(remaining):
            seen[x]=j
            x+=d
            if x in seen:
                i = seen[x]
                m = [p for p in seen if seen[p]>=i]
                Y = [0]*(max(m)-min(m)+1)
                for p in m:
                    Y[p-min(m)] = remaining[seen[p]]
                out.extend(Y)
                del remaining[i:j+1]
                break
        else:
            raise AssertionError
    assert out.count(0) <= (L-1)*L*(L+1)//2
    assert Counter(steps)==Counter(d for d in out if d)
    assert sorted(i+d for i,d in enumerate(out))==list(range(len(out)))
    return out


def arithmetic(shifts, need):
    """Nonnegative integers scaling these offsets to produce 'need'."""
    from collections import deque
    p = min((i for i,a in enumerate(shifts) if a>0),key=shifts.__getitem__)
    n = next(i for i,a in enumerate(shifts) if a<0)
    a=shifts[p]
    prev={0:None}; q=deque([0])
    while q and need%a not in prev:
        x=q.popleft()
        for j,t in enumerate(shifts):
            r=(x+t)%a
            if r not in prev:
                prev[r]=(x,j);q.append(r)
    x=need%a
    if x not in prev:
        return None
    W=[0]*len(shifts)
    while x:
        x,j=prev[x];W[j]+=1
    s=sum(d*t for d,t in zip(shifts,W))
    if s>need:
        b=-shifts[n]
        h=a//gcd(a,b)
        extra=h*((s-need+h*b-1)//(h*b))
        W[n]+=extra;s-=extra*b
    W[p]+=(need-s)//a
    assert min(W)>=0 and sum(a*x for a,x in zip(shifts,W))==need
    return W


def construct(X,x,Z,other,extra,rng,mathgap=None):
    k=len(X)
    signs=[1 if i<j else -1 for i,j in enumerate(other)]
    assert all(0<=j<k-1 and j!=i for i,j in enumerate(other))
    B,R,C=ranks(X,x,Z,signs)
    index={v:i for i,v in enumerate(B)}
    pivots=[j for j,h in enumerate(Z) if 1 in h]
    if mathgap is not None:
        assert 0<mathgap<k-2
        pivots=[mathgap]
    foreign=[[] for _ in Z]
    for i,H in enumerate(X):
        for t,c in enumerate(H):
            for u in range(c):
                j=rng.choice(pivots)
                a=signs[j]*(index['h',i,t]-R[j])
                foreign[j].append((a,('l',i,t,u)))
    z=[0 for _ in Z]
    def leaf(j):
        z[j]+=1
        return 'z',j,z[j]-1
    A=[]
    for i,heads in enumerate(Z):
        A.append(('X',i))
        own=list(heads)
        g=len(heads)
        l=other[i]
        b=signs[i]*(R[l]-R[i])
        assert b>C[i]
        f=foreign[i]
        base=[]
        if i==mathgap:
            shifts=[signs[i]*(s-R[i]) for s in R]
            W=arithmetic(shifts,-sum(a for a,u in f))
            if W is None:
                return None
            bag={}
            for a,u in f:
                bag.setdefault(a,[]).append(u)
            for j,d in enumerate(W):
                for _ in range(d):
                    bag.setdefault(shifts[j],[]).append(leaf(j))
            for a in pad([d for d,L in bag.items() for _ in L]):
                base.append(bag[a].pop() if a else leaf(i))
            f=[]
        S={}
        def place(p,u):
            assert p>=0 and p not in S
            S[p]=u
        def path(p,h):
            for _ in range(h):
                place(p,leaf(l)); p+=b
            return p
        if f:
            assert heads[0]==1
            place(0,('H',i,0))
            v=1
            rng.shuffle(f)
            for a,u in f:
                assert a
                if a>0:
                    place(v,u); v+=a
                elif a%b:
                    h=(-a+b-1)//b
                    v=path(v,h)
                    place(v,u); v=path(v+a,h)
                else:
                    h=-a//b
                    place(path(v+1,h),u)
                    v=path(v,h+1)
            r=path(v,g)-1
        else:
            r=g*b
        p=0
        for t,c in enumerate(own):
            if not (t==0 and f):
                h = t if f else t+1
                s = r-h*b
                place(s,('H',i,t))
                for u in range(p+1,p+c+1):
                    assert path(s+u,h)==r+u
            p+=c
        assert all(0<=s<r for s in S)
        gap=[leaf(i) for _ in range(extra[i])]+base
        gap += [S[s] if s in S else leaf(i) for s in range(r)]
        if signs[i]<0:
            gap.reverse()
        A.extend(gap)
    A.append(('X',k-1))
    if mathgap is None:
        T=sum(map(sum,X)); G=sum(map(len,Z))
        assert sum(z)-sum(extra) <= (len(B)-1)*(3*T+G)
    return replay(X,x,Z,z,B,A),sum(z)


def pairs(widths,rng):
    k=len(widths)
    X=[[a] for a in widths]; x=[0]*k; Z=[[] for i in range(k-1)]
    B,R,C=ranks(X,x,Z,[1]*(k-1))
    gaps=[[] for _ in Z]
    l=[0]*k; z=[0]*(k-1)
    def child(i):
        l[i]+=1
        return 'l',i,0,l[i]-1
    def donor(i):
        z[i]+=1
        return 'z',i,z[i]-1
    T=[0]*(k-1)
    for i in range(1,k-1):
        T[i]=(widths[i]-T[i-1])%2
    for i,d in enumerate(T):
        if d:
            gaps[i].extend([child(i+1),child(i)])
    L=[0]*(k-1); R=[0]*(k-1)
    for i in range(1,k-1):
        h=(widths[i]-T[i]-T[i-1])//2
        t=0 if i<2 else h if i+1>=k-1 else rng.randrange(h+1)
        if t:
            R[i-2]=t
        if h>t:
            L[i+1]=h-t
    shared=0
    for j in range(k-1):
        d=min(L[j],R[j]);shared+=d
        for _ in range(d):
            gaps[j].extend([child(j+2),child(j+2),donor(j),child(j-1),child(j-1)])
        for _ in range(L[j]-d):
            gaps[j-1].extend([donor(j),child(j-1),child(j-1)])
        for _ in range(R[j]-d):
            gaps[j+1].extend([child(j+2),child(j+2),donor(j)])
        assert z[j]==max(L[j],R[j])
        gaps[j].extend([donor(j) for _ in range(rng.randrange(5))])
    A=[child(0) for _ in range(widths[0]-l[0])]
    for i,gap in enumerate(gaps):
        A.append(('X',i));A.extend(gap)
    A.append(('X',k-1))
    A.extend(child(k-1) for _ in range(widths[-1]-l[-1]))
    return replay(X,x,Z,z,B,A),shared


if __name__=="__main__":
    rng=Random(431245)
    for mode in 'ABC':
        count,edges,other=0,0,0
        for it in range(3000):
            k=rng.randrange(3 if mode=='A' else 4,14)
            if mode=='C':
                a,b=pairs([rng.randrange(1,22) for _ in range(k)],rng)
            else:
                X=[[rng.randrange(1,8) for _ in range(rng.randrange(0 if mode=='B' or it%20 else 1,4))] for _ in range(k)]
                x=[rng.randrange(4) for _ in X]
                Z=[sorted(rng.randrange(1,7) for _ in range(rng.randrange(5))) for _ in range(k-1)]
                Y=[rng.choice([j for j in range(k-1) if j!=i]) for i in range(k-1)]
                if mode=='A':
                    if it%20==0:
                        X=[[] for _ in X]
                    else:
                        Z[rng.randrange(k-1)].insert(0,1)
                p=construct(X,x,Z,Y,[rng.randrange(3) for _ in Z],rng,
                            rng.randrange(1,k-2) if mode=='B' else None)
                if p is None:
                    continue
                a,b=p
            count+=1;edges+=a;other+=b
        print(mode,count,edges,other)
