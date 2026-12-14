"""Independent checks for the two-prime theorem, CPython 3.10+."""
from fractions import Fraction as F
from random import Random
from itertools import product
from math import gcd
from collections import Counter

def coords(xs,p):
    z=F(0)
    out=[]
    for a in reversed(xs):
        z=(a-z)/p
        out.append(z)
    return out[::-1]

def energy(b,t):
    z=F(0)
    e=F(0)
    for a in b:
        e+=a*a+2*a*z
        z=(z+a)*t
    return e

def cond(a,b,d,pal,c):
    # Polynomial via Kronecker substitution; actual coefficient upper
    # bound (len(pal)-1)**(r-1) < 2**(2*r) for fixed root color.
    r=3+d+sum(a+b)
    q=1<<(2*r)
    X=[q**i for i in pal]
    W=[sum(X)-x for x in X]
    j=pal.index(c)
    H=X[j]*W[j]**d
    for row in (a,b):
        U=[1]*len(pal)
        for k,t in enumerate(reversed(row)):
            C=[x*w**(t-(k>0))*u for x,w,u in zip(X,W,U)]
            U=[sum(C)-u for u in C]
        H*=U[j]
    n=m=j=0
    while H:
        H,x=divmod(H,q)
        m+=j*x
        n+=x
        j+=1
    assert n==(len(pal)-1)**(r-1)
    return F(m,n)

def palette(a,b,d,s,p):
    x,y=coords(a,p),coords(b,p)
    t=F(-1,p)
    r=3+d+sum(a+b)
    A=d+1+s-x[0]-y[0]
    B=1+t*(d+2-x[0]-y[0])
    assert A+(p+1)*sum(x+y)==r+s-2
    assert energy(a[::-1]+(d+s+1,)+b,t)==A*A+(p*p-1)*sum(u*u for u in x+y)
    if p==2:
        y=cond(a,b,d,(0,1,2),1)+cond(a,b,d,(0,2,3),3)
        assert y-F(8,3)*r==F(4,3)*B
    else:
        for c in range(4):
            y=cond(a,b,d,(0,1,2,3),c)
            assert y-F(3,2)*r==(c-F(3,2))*B

def check_l(l):
    q=l+(0,0)
    n=len(l)
    d=[6*q[j]+5*q[j+1]+q[j+2] for j in range(n)]
    for p in (2,3):
        assert coords(d,p)==[(5-p)*q[j]+q[j+1] for j in range(n)]
    if min(d)<-4:
        return 'excluded'
    assert sum(l)>=0
    if sum(l)>0:
        return 'positive'
    i=0
    while i<n:
        if not l[i]:
            i+=1
            continue
        assert l[i]<0 and q[i+1]==-l[i]
        if i>0 and l[i-1]==0:
            assert l[i]==-1 and d[i-1]==-4 and d[i]<0
        i+=2
    return 'paired' if any(l) else 'zero'

if __name__=='__main__':
    rng=Random(31785)
    for _ in range(220):
        def row():return tuple(rng.randint(1,7) for i in range(rng.randint(1,4)))
        a,b=row(),row()
        d,s=rng.randrange(6),rng.randrange(100)
        for p in (2,3):
            palette(a,b,d,s,p)
    print('direct palette and energy cases',440)
    print('integral carry words',Counter(check_l(l) for l in product(range(-2,3),repeat=6)))
    tested=0
    for h,u in product(range(2,72),range(80)):
        M=9*h+24+u
        N=M+h
        t=F(6*N,7)+3
        assert 49*(5*t*(N-t)-3*h*(2*M+h))==207*h*h+306*h*u+2094*h+30*u*u+915*u+2475
        assert N/2<t<M<N
        assert 7*(t-1)==6*(N+2)+2
        tested+=1
    print('concentration checks',tested)
