# Python 3, exact integer checks of the two-coordinate signature modulo 27.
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
    # Compute (-1)^sum(d) F(1+3z)/3^(len(d)+1) modulo 3^(1+e).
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



def pred(d):
    L=len(d)+1
    U=[0]+[x-1 for x in d]
    r=[int(x>0) for x in U]
    z=[int(x==1) for x in U]
    def h(i):return (1,) if i==1 else H(i-2)
    def a(i):return () if i==1 else plus(h(i),scale(H(i-1),-1,3),3)
    terms=[]
    for i in range(1,L):
        terms.append(scale(mul(H(i-1),H(L-i-1),3),-U[i],3))
        terms.append(scale(mul(h(i),h(L-i),3),z[i],3))
        T=(1-r[i])*sum(U[:i])+(1-r[L-i])*sum(U[L-i+1:])
        if i>1:terms.append(scale(mul(a(i),h(L-i),3),-T,3))
        for j in range(i+1,L):
            if r[i] and r[j]:
                terms.append(mul(h(i),mul(h(j-i),h(L-j),3),3))
    return trim(sm(terms,3))


@lru_cache(None)
def fact(a,b):
    # (1-y)^a (1+y)^b
    if a:return mul((1,-1),fact(a-1,b),3)
    if b:return mul((1,1),fact(a,b-1),3)
    return (1,)


def S(a,k):
    return k*(0,)+a


@lru_cache(None)
def Y(i):
    # (1-y)^2 Y_i
    if i==1:return (1,1)
    return plus(fact(2,0),S(fact(2,0),i-2),3)


def num(d):
    L=len(d)+1
    U=[0]+[x-1 for x in d]
    r=[int(x>0) for x in U]
    terms=[]
    for i in range(1,L):
        D=U[i]+U[L-i]
        M=r[i]*sum(U[:i])+r[L-i]*sum(U[L-i+1:])
        terms.append(scale(S(fact(6,0),i+1),-4*D,3))
        terms.append(scale(S(fact(6,1),i+1),-2*D,3))
        terms.append(scale(S(fact(7,1),i),2*M,3))
        if U[i]==1:
            terms.append(S(mul(fact(2,2),mul(Y(i),Y(L-i),3),3),2))
        for j in range(i+1,L):
            if r[i] and r[j]:
                a=mul(mul(Y(i),Y(j-i),3),Y(L-j),3)
                terms.append(scale(S(mul(a,fact(2,2),3),2),-1,3))
    return trim(sm(terms,3))


def check(d,ds,f,f0):
    L=len(d)+1
    m=plus(f,scale(f0,-1,27),27)
    assert all(c%9==0 for c in m)
    h=trim([c//9 for c in m])
    def diff(fun):return trim(plus(fun(d),scale(fun(ds),-1,3),3))
    assert h==diff(pred), (d,ds,h,diff(pred))
    assert all(c==0 for c in h[1::2]) and len(h)<=L+3
    rhs=sm([scale(S(fact(k+2,L+2-k),2),h[k]*(-1)**(k//2+L),3) for k in range(0,len(h),2)],3)
    assert trim(rhs)==diff(num),(d,ds,trim(rhs),diff(num))


def sweep():
    count=0
    for L in range(4,9):
        seen={}
        for d in product((1,2,3,5),repeat=L-1):
            h=signature(d,2)
            sig=(sum(d),tuple((a==1)+(b==1) for a,b in zip(d,d[::-1])))
            if sig in seen:
                ds,h0=seen[sig]
                check(d,ds,h,h0)
                count+=1
            else:seen[sig]=d,h
    print("modulo-27 comparisons:",count)
if __name__=='__main__':sweep()
