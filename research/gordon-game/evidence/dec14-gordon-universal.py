"""Replay algebra only: reachability for sufficiently large primes invokes M-P, not this script."""
from functools import lru_cache
from itertools import permutations
P = 2**521 - 1
T = {1,2}
V = {0,1,3}
def legal(p,D,Y,k): return {(k-y)%p:y for y in Y if (k-y)%p in D}
def valid(p,D,Y,k):
    assert k==sum(D)%p and 0 not in D and k not in Y and len(D)==len(Y)
    assert not D & T and not V & {(-z)%p for z in Y|{k}}
    assert (len(D)+len(T)+1)**2<=p and not D & {(-d)%p for d in D}
def geo(n,E):
    nxt={v:[] for v in range(n)}
    for u,v in E: nxt[u].append(v)
    @lru_cache(None)
    def g(u,U):
        return any(not g(v,U|{v}) for v in nxt[u] if v not in U)
    return g(0,frozenset({0}))
def expand(n,E):
    H=[]
    for u,v in E:
        H.extend([(u,n),(n,n+1),(n+1,v)])
        n+=2
    return n,H
def check(n,E,full):
    p=P
    A=[2*16**(4+i) for i in range(n)]
    k=A[0]
    B={(u,v):(A[u]-A[v])%p for u,v in E}
    C={e:(d*pow(2,-1,p))%p for e,d in B.items()}
    D=set(B.values())
    if full:
        D |= set(C.values()) | set(A[1:])
    D |= {2**300,2**330}
    D.add((k-sum(D))%p)
    assert len(D)==(len(E)*2+n+2 if full else len(E)+3)
    Y=D.copy() if full else set(A[1:]) | {2**(352+i*2) for i in range(len(D)-n+1)}
    assert len(D&Y)==len(D)*int(full)
    valid(p,D,Y,k)
    moves={a:set() for a in Y|{k}}
    for (u,v),d in B.items():
        if v: moves[A[u]].add((d,A[v]))
        if full:
            if v: moves[A[u]].add((A[v],d))
            moves[d].add((C[u,v],C[u,v]))
    for a in Y|{k}:
        assert set(legal(p,D,Y,a).items())==moves[a]
    def play(a,D,Y):
        m=legal(p,D,Y,a)
        return any(not play(y,D-{d},Y-{y}) for d,y in m.items())
    return play(k,D,Y)
def trap(p,r,L):
    a=2**(r+3)
    R={a>>j for j in range(1,L+1)} | {2*a+i for i in range(r-1-L)}
    k=100*r*a
    z=k-a
    b=k-sum(R)
    D=R|{b}
    Y={z}|{z+v for v in R}
    valid(p,D,Y,k)
    assert not D&Y and not legal(p,D,Y,z)
    for _ in range(L):
        a//=2
        assert legal(p,D,Y,k)=={a:z+a}
        D.remove(a)
        Y.remove(z+a)
        k=z+a
    assert not legal(p,D,Y,k)
def run():
    total=0
    for n in range(1,5):
        arcs=list(permutations(range(n),2))
        for bits in range(1<<len(arcs)):
            E=[e for i,e in enumerate(arcs) if bits>>i&1]
            v=geo(n,E)
            m,H=expand(n,E)
            assert geo(m,H)==v
            assert check(m,H,True)==v
            if len(H)>=m-1:
                assert check(m,H,False)==v
            total+=1
    c=0
    for r in range(2,121):
        for L in range(r-1):
            trap(P,r,L)
            c+=1
    print('graphs',total,'trap profiles',c)
if __name__=='__main__': run()
def checkpairs(n,E):
    p=P
    A=[16**(i+1) for i in range(n+2*len(E)+45)]
    k=A[0]
    D={k}
    m={a:set() for a in A[:n]}
    for i,(u,v) in enumerate(E):
        a,b=A[n+2*i:n+2*i+2]
        z=a+b-A[u]
        for x,y in [(A[u],a),(a,b),(b,A[v]),(b,z)]:
            D.update({(x-y)%p,(y-x)%p})
            m.setdefault(x,set()).add(y)
            m.setdefault(y,set()).add(x)
    assert len(D)==6*len(E)+1
    Y=set(m)-{k}
    Y.update(A[n+2*len(E):n+2*len(E)+len(D)-len(Y)])
    assert len(D)==len(Y) and not D&Y and sum(D)%p==k
    assert D & {(-d)%p for d in D}==D-{k}
    for x in Y|{k}:
        assert set(legal(p,D,Y,x).values())==m.get(x,set())-{k}
    def go(x,D,Y):
        return any(not go(y,D-{d},Y-{y}) for d,y in legal(p,D,Y,x).items())
    return go(k,D,Y)
def replay():
    total=0
    for n in range(1,5):
        arcs=list(permutations(range(n),2))
        for bits in range(1<<len(arcs)):
            E=[e for i,e in enumerate(arcs) if bits>>i&1]
            if len(E)<n-1:continue
            assert checkpairs(n,E)==geo(n,E)
            total+=1
    print('paired',total)
if __name__=='__main__':replay()
