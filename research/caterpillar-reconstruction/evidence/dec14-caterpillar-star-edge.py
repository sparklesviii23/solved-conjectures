"""Direct arithmetic replay for the pendant-star transfer obstruction.
Python 3.10+, no dependencies. Does not infer universal statements from samples.
"""
from fractions import Fraction as F
from random import Random
from math import comb

def v(x):
    if not x:return 9999
    a,b=F(x).as_integer_ratio()
    t=0
    while a%3==0:
        t+=1
        a//=3
    while b%3==0:
        t-=1
        b//=3
    return t

def xx(a,p):
    y=[]
    u=F(0)
    for c in reversed(a):
        u=(c-u)/p
        y.append(u)
    return y[::-1]

def fx(a,r):
    n=1+sum(a)+r
    q=1<<(2*n+3)
    X=[q**i for i in range(4)]
    W=[sum(X)-x for x in X]
    A=[1]*4
    for j,b in enumerate(a[::-1]):
        C=[x*w**(b-(j>0)+(r if j+1==len(a)else 0))*h for x,w,h in zip(X,W,A)]
        A=[sum(C)-c for c in C]
    S=sum(C)
    # Score bins for centered total.
    y=[0]*5
    j=0
    while S:
        S,c=divmod(S,q)
        z=2*j-3*n
        y[0]+=c
        h=c
        for i in range(1,5):
            h*=z-2*(i-1)
            y[i]+=h
        j+=1
    assert y[0]==4*3**(n-1)
    k=1
    for i in range(1,5):
        k*=2*i
        y[i]=F(y[i]*3**i,k*y[0])
    return y

def direct(a,r):
    x=xx(a,3)
    y=fx(a,0)
    z=fx(a,r)
    n=1+sum(a)
    m=len(a)
    assert y[1]==z[1]==0
    assert y[2]==F(45,8)*(1-x[0])**2+5*(n-m+sum((1-t)**2 for t in x[1:]))
    d=(z[2]-y[2])/r
    assert d==F(5,8)*(r+2+6*x[0])
    h=F((r-1)*(r-2),6)
    assert v((z[4]-y[4])/r-h*d)>=1-m
    return (z[4]-y[4])/r-d*y[2]

def delta(z):
    z=[0]+z
    m=len(z)-1
    d=[6*z[i-1]+23*z[i]+16*z[i+1]+3*z[i+2]for i in range(1,m-1)]
    return d+[6*z[m-2]+23*z[m-1]+15*z[m],6*z[m-1]+18*z[m]]

def test(z):
    a=delta(z)
    k=xx(a,3)
    assert k[0]==xx(a,2)[0]==0
    assert v(sum(x*(-3)**j for j,x in enumerate(k)))>=len(a)
    if any(a):
        b=[x for x in a if x]
        assert b[0]%3==0 and b[-1]%6==0 and max(map(abs,a))>=17
    return a

if __name__=='__main__':
    R=Random(31785)
    for _ in range(240):
        a=[R.randint(1,5)for j in range(R.randint(2,6))]
        r=R.choice((1,2,3,6,8,9,12,18,27))
        direct(a,r)
    print('direct fourth coefficients',240)
    for _ in range(2200):
        z=[0,0]+[R.randint(-5,5) for j in range(R.randint(1,21))]
        z[-1]*=3
        test(z)
    print('integral stencils',2200)
    d=test([0,0,-1,1,0])
    assert d==[-3,-13,-7,17,6]
    a=[max(1,1-t)for t in d]
    b=[x+t for x,t in zip(a,d)]
    assert a[-1]%3 and b[-1]%3
    assert direct(a,1)!=direct(b,1)
    print('arithmetic boundary example differs in degree four',d)
