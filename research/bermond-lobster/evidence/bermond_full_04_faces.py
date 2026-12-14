"""Replay paired junctions; no external dependencies.
Run python3 bermond_full_04_faces.py (do not disable asserts).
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



def schedule(b,U,target,requests):
    """Euler decomposition and legal-order witness, then independent replay."""
    W=set(U)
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


def moves(b,U,target,requests):
    """Return owner/slot records: 'n' native, 'd' donor, tuples X-leaves."""
    W=set(U); A=[]
    for t,i in schedule(b,U,target,requests):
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
    assert W==target
    return A



from itertools import permutations


def choose(C,D,width,A):
    b=C+D+len(width)+1
    m=len(width)
    assert C>=D>=1
    if A and A%gcd(b,*width)==0:
        F=next(t for t in permutations(range(1,b),m) if (A+sum(v*w for v,w in zip(t,width)))%b==0)
        return list(F),None,0,'sum'
    if A:
        K=sum(i*w for i,w in enumerate(width,1))
        for sign in (1,-1):
            for g in range(1,b):
                if gcd(g,b)>1 or (A+(D+sign*K)*g)%b:
                    continue
                F=[(sign*i*g)%b for i in range(1,m+1)]
                first=(m+1 if sign==1 else 1)
                V={(j*g)%b for j in range(first,first+D)}
                assert ((first+D)*g)%b not in F+[0]
                return F,V,g,'unit'
        return None
    W=width+[-sum(width)]
    nz=[i for i,w in enumerate(W) if w%b]
    if len(nz)==2 and gcd(W[nz[0]],b)==1:
        # Set exceptional coefficient positions inside [0,C+m-1].
        u,v=nz
        diff=-D*pow(W[u],-1,b)%b
        if diff>b//2:
            diff-=b
        assert 1<=abs(diff)<=C+m-1
        z=[None]*len(W)
        z[u]=max(diff,0); z[v]=max(-diff,0)
        free=iter(i for i in range(C+m) if i not in z)
        z=[next(free) if t is None else t for t in z]
        V={(i-z[-1])%b for i in range(C+m,C+m+D)}
        return [(i-z[-1])%b for i in z[:-1]],V,1,'exception'
    F=next(t for t in permutations(range(1,b),m) if sum(v*w for v,w in zip(t,width))%b==0)
    return list(F),None,0,'zero'



def cyclic(C,D,m,A):
    # Permutation with C copies of -delta, D of gamma, m fixed,
    # one edge -A -> 0.  Tagged displacements may coincide.
    b=C+D+m+1
    delta,gamma=next((i,j) for i in range(b) for j in range(b)
                       if (C*i-D*j-A)%b==0)
    slope=[(-delta)%b,gamma,0]
    x=-A%b
    tags=[set() for _ in slope]
    left=[C,D,m]
    def go(inset,outset):
        if not inset:
            assert not outset
            return True
        choices=None
        for i in inset:
            S=[j for j,r in enumerate(slope) if left[j] and (i+r)%b in outset]
            if not S:return False
            if choices is None or len(S)<len(choices):t=i;choices=S
        for j in choices:
            tags[j].add(t);left[j]-=1
            if go(inset-{t},outset-{(t+slope[j])%b}):return True
            left[j]+=1;tags[j].remove(t)
        return False
    assert go(set(range(b))-{x},set(range(1,b)))
    U,V,F=tags
    assert {(u-delta)%b for u in U}|{(v+gamma)%b for v in V}|F==set(range(1,b))
    return U,V,F,delta,gamma


def hall(C,D,width,A):
    b=C+D+len(width)+1
    assert A
    if A%gcd(C,D,b):
        return None
    U,V,F,d,g=cyclic(C,D,len(width),A)
    for f in permutations(sorted(F)):
        h=A-sum(a*t for a,t in zip(width,f))
        for u in range(1,b):
            if gcd(u,b)>1 or (u*h-A)%b:continue
            T=lambda S:{u*x%b for x in S}
            L=T(U);R=T(V);v=-A*u%b
            left=L if 0 not in L else (L-{0})|{v}
            right=R if 0 not in R else (R-{0})|{v}
            return [u*x%b for x in f],left,right,L,R,u*d%b,u*g%b,'left' if 0 in L else 'right'
    return None


def actual(X,x,Z,j,extra,rng):
    k=len(X); signs=[1]*(j+1)+[-1]*(k-2-j)
    B,R,C=ranks(X,x,Z,signs)
    b=R[j+1]-R[j]
    radius=R[j]
    n,d=C[j:j+2]
    m=b-n-d-1
    assert n>=d>0 and m==len(X[j+1])+x[j+1]
    owners=B[radius+n+1:radius+n+1+m]
    left=B[radius+1:radius+1+n]
    right=B[radius+n+1+m:radius+b]
    P={v:i for i,v in enumerate(B)}
    outer=sum((P['h',h,t]-radius)*c for h,G in enumerate(X) for t,c in enumerate(G) if h!=j+1)%b
    width=X[j+1]+[0]*x[j+1]
    f=gcd(b,*width)
    special=hall(n,d,width,outer) if outer%f else None
    if special is not None:
        F,U,V,Lt,Rt,dl,g,kind=special
    else:
        sol=choose(n,d,width,outer)
        if sol is None:
            if outer%f==0 or (outer%gcd(n,d,b)==0 and
                    all(a%minpower(b,p,outer)==0 for p in primes(b) for a in width)):
                raise AssertionError((b,n,d,width,outer))
            return None
        F,V,g,kind=sol
        dl=0
    assert len(F)==m and len(set(F))==m and 0 not in F
    available=set(range(1,b))-set(F)
    for v,t in zip(F,owners):
        B[radius+v]=t
        P[t]=radius+v
    requests=[(P['h',h,t]-radius,('l',h,t,u)) for h,G in enumerate(X)
              for t,c in enumerate(G) for u in range(c)]
    rng.shuffle(requests)
    if V is None:
        # Reserve one excluded point, if any shifts are nonzero.
        forced=set(); forbidden=set()
        for a,t in requests:
            if a%b:
                u=min(available)
                forced.add(u);forbidden.add((u+a)%b)
                break
        U=forced|set(sorted(available-forced-forbidden)[:n-len(forced)])
        V=available-U
    else:
        U=available-V
    if special is None:
        Lt=available-{(x+g)%b for x in V}
        Rt=V
    V2={(x+g)%b for x in Rt}
    U2={(x-dl)%b for x in Lt}
    assert U|V==available==U2|V2 and len(V)==len(V2)==d and len(U)==len(U2)==n
    assert (sum(Lt)+sum(Rt)-sum(U)-sum(V)-sum(a for a,t in requests))%b==0
    for u,v in zip(sorted(U),left):
        B[radius+u]=v
    for u,v in zip(sorted(V),right):
        B[radius+u]=v
    P={v:i for i,v in enumerate(B)}
    mirror=lambda W:{-v%b for v in W}
    slots=moves(b,U,Lt,[] if kind=='right' else requests)
    slots2=moves(b,mirror(V),mirror(Rt),[(b-a,t) for a,t in requests] if kind=='right' else [])
    z=[0]*len(Z)
    def L(i):
        z[i]+=1
        return 'z',i,z[i]-1
    A=[]
    for h,H in enumerate(Z):
        A.append(('X',h))
        donor=h+signs[h]
        step=signs[h]*(R[donor]-R[h])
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
                    put(y,L(donor))
        rows=[L(h) for _ in range(extra[h])]+[v or L(h) for v in Q]
        if h==j:
            rows.extend(L(h) if t=='n' else L(donor) if t=='d' else t for t in slots)
            rows.extend(L(donor) if i in Lt else L(h) for i in range(dl))
        if h==j+1:
            rows.extend(L(h) if t=='n' else L(donor) if t=='d' else t for t in slots2)
            rows.extend(L(donor) if (-i)%b in Rt else L(h) for i in range(g))
        A.extend(rows if signs[h]>0 else reversed(rows))
    A.append(('X',k-1))
    assert sum(z)-sum(extra)<=(len(B)-1)*(sum(map(len,Z))+3*len(requests)+2)
    return kind,replay(X,x,Z,z,B,A)


def primes(b):
    return [p for p in range(2,b+1) if b%p==0 and all(p%i for i in range(2,p))]


def minpower(b,p,a):
    v=1
    while b%(v*p)==0 and a%v==0:
        v*=p
    return v


if __name__=='__main__':
    rng=Random(145883);count=Counter();edges=0
    for it in range(2500):
        k=rng.randrange(3,8)
        X=[[rng.randrange(1,7) for _ in range(rng.randrange(3))] for _ in range(k)]
        x=[rng.randrange(3) for _ in range(k)]
        Z=[[rng.randrange(1,6) for _ in range(rng.randrange(3))] for _ in range(k-1)]
        j=rng.randrange(k-2)
        for i in (j,j+1):
            if not Z[i]:Z[i]=[rng.randrange(1,7)]
        if sum(Z[j])<sum(Z[j+1]):Z[j],Z[j+1]=Z[j+1],Z[j]
        if it%2:
            X=[u if i==j+1 else [] for i,u in enumerate(X)]
        if it%5==1:
            X[j+1]=[1]
            x[j+1]=rng.randrange(3)
        a=actual(X,x,Z,j,[rng.randrange(5) for _ in Z],rng)
        b=sum(Z[j])+sum(Z[j+1])+len(X[j+1])+x[j+1]+1
        if a is None:
            assert it%2==0 and any(b%i==0 for i in range(2,b))
            continue
        kind,sc=a; count[kind]+=1;edges+=sc
    print(count,edges)
