"""Rational verification of successive two-coordinate noisy bounds."""
from fractions import Fraction as F
import itertools
v=F(793129,1000000);alpha=(1-v)/3;q=v+alpha
def node(i,n):return F(i,n)*min(F(1),F(4*i,n))
def upperok(y,b):
    # All y_i below correspond to eigenvalues (not densities).
    if min(b)<=alpha*max(y):return False
    if any(bi<q*yi for bi,yi in zip(b,y)):return False
    for i,j in itertools.combinations(range(3),2):
        X,Y=y[i],y[j]
        si,sj=b[i]-q*X,b[j]-q*Y
        a=si*(b[i]-alpha*Y)
        c=sj*(b[j]-alpha*X)
        m=si*(b[j]-alpha*X)+sj*(b[i]-alpha*Y)-alpha*q*(X-Y)**2
        if min(a,c)<0 or (m<0 and m*m>4*a*c):return False
    return True
def read(n,fn):
    data={}
    with open(fn) as f:
        for line in f:
            i,j,*raw=map(int,line.split())
            b=tuple(F(k,10**11) for k in raw)
            assert len(b)==3
            x=node(i,n);r=F(j,n)
            y=(F(1),x,x*r)
            assert upperok(y,b),(i,j)
            data[i,j]=sum(y)-sum(b)
    assert len(data)==(n+1)**2
    # At t=0 the trace functional at the point can be bounded by equality.
    for j in range(n+1):data[0,j]=F(0)
    return data
