# Python 3, exact integer checks of the p-adic signature and two distance decoders.
from itertools import product
from collections import defaultdict
from functools import lru_cache


def plus(A, B, m):
    return tuple(((A[i] if i<len(A) else 0)+(B[i] if i<len(B) else 0)) % m for i in range(max(len(A),len(B))))


def mul(A, B, m):
    r=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        if a:
            for j,b in enumerate(B):r[i+j]+=a*b
    return tuple(t%m for t in r)


def scale(A, t, m):
    return tuple(a*t%m for a in A)


def sm(vals, m):
    r=(0,)
    for x in vals:r=plus(r,x,m)
    return r


def trim(x):
    return tuple(x[:max([i+1 for i,a in enumerate(x) if a]+[0])])


def signature(d, e):
    # d = list of gaps, endpoints included among marks.
    # Compute (-1)^sum(d) F(1+3z)/3^(len(d)+1) modulo 3^(3+e).
    m=3**(1+e)
    X=[(1,),(1,3),(1,6,9),(1,9,27,27)]
    V=[tuple(a//3 for a in sm([X[j] for j in range(4) if i!=j],3*m)) for i in range(4)]
    v=V
    for h in reversed(d):
        for _ in range(h):
            y=[mul(a,b,m) for a,b in zip(X,v)]
            t=scale(sm(y,m),-1,m)
            v=[plus(a,t,m) for a in y]
        v=[mul(a,b,m) for a,b in zip(V,v)]
    return trim(sm([mul(a,b,m) for a,b in zip(X,v)],m))


@lru_cache(None)
def H(j):
    # H_j=2 z^2 B_j, B_j = even part of (1+t)^j, t^2=-z^2.
    from math import comb
    return (0,0)+tuple(0 if i%2 else 2*comb(j,i)*(-1)**(i//2)%3 for i in range(j+1))


def pred(d, ds, a, c, e):
    # Predicted signature difference divided by 3^e.
    L=len(d)+1
    r=(0,)
    def h(i):return (1,) if i==1 else H(i-2)
    for i,(x,y) in enumerate(zip(d,ds),1):
        z=(x==a)-(y==a)
        if e==a:
            r=plus(r,scale(mul(h(i),h(L-i),3),z*(-1)**a,3),3)
        if e>=2:
            r=plus(r,scale(mul(H(i-1),H(L-i-1),3),z*(c//3**(e-2)),3),3)
    return trim(r)


def dist(d):
    n=sum(d); p=0;u=0;v=0;w=0;z=0
    for i,x in enumerate(d):
        if i:
            u+=(-2)**p;v+=(-2)**(n-p)
            w+=(-3)**p;z+=(-3)**(n-p)
        p+=x
    a=(((-2)**(n+1)-1)//(-3))
    b=(((-3)**(n+1)-1)//(-4))
    return (n,(a+u)*(a+v)%2**(n-1),(b+w)*(b+z)%3**(n-1))


def census():
    pairs=rows=orders=0
    for a,b,rmax in [(1,2,6),(1,6,6),(2,3,8),(2,4,8),(2,5,7),(3,4,8),(3,6,7),(3,9,6),(3,12,5),(4,7,6),(4,13,5),(5,14,5)]:
        c=b-a
        e=2
        while c%3**(e-1)==0:e+=1
        e=min(a,e)
        for r in range(2,rmax+1):
            bank={};signatures={}
            for d in product((a,b),repeat=r):
                t=signature(d,e)
                key=sum(d);ds,r0=bank.setdefault(key,(d,t))
                diff=plus(t,scale(r0,-1,3**(1+e)),3**(1+e))
                assert all(c0%3**e==0 for c0 in diff)
                assert trim([c0//3**e for c0 in diff])==pred(d,ds,a,c,e)
                sym=tuple(a0+b0 for a0,b0 in zip(d,d[::-1]))
                assert signatures.setdefault((key,t),sym)==sym
                pairs+=1
    for a,b in [(2,3),(2,7),(3,9),(3,13),(4,31),(6,37)]:
        for r in range(2,16):
            seen={}
            for d in product((a,b),repeat=r):
                y=tuple(x+z for x,z in zip(d,d[::-1]))
                assert seen.setdefault((dist(d),y),min(d,d[::-1]))==min(d,d[::-1])
                rows+=1
    for a,b,r in [(4,5,14),(6,8,10),(8,11,8),(10,14,7)]:
        seen={}
        for s in range(1,r+1):
            for d in product(range(a,b+1),repeat=s):
                assert seen.setdefault(dist(d),min(d,d[::-1]))==min(d,d[::-1])
                orders+=1
    print(pairs,rows,orders)


if __name__=="__main__":census()
