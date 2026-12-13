"""Two exact local obstructions with a common horizontal line."""
from fractions import Fraction as F
from math import isqrt
import json
from pathlib import Path
assert __debug__
V=F(79313,100000);alpha=(1-V)/3
N=10**14
def root(x):
    assert x>=0
    z=isqrt((N*N*x.numerator)//x.denominator)
    assert z*z<=N*N*x<(z+1)**2
    return F(z,N),F(z+1,N)
def T(x,n):
    t=[F(1),x]
    while len(t)<n:t.append(2*x*t[-1]-t[-2])
    return t[:n]
def profiles(u):
    v=[b*b for b in u]
    for i in range(len(u)):
        for j in range(i):
            v.extend([(u[i]-u[j])**2,(u[i]+u[j])**2])
    return v
def score(x,r,t,a,b,z,R):
    h=T(2*x/F(637415,1000000)-1,5)
    w=T(r,7)
    values=[]
    for u in h:
        for v in [t*t,t*a,t*b,a*a,a*b,b*b,F(0)]:
            values.extend(2*u*v*c for c in [x-F(1,3),R*r,(1-x)/2])
        values.extend([F(0)]*6)
    d=[t,a,b,F(0)]
    P=profiles(d+[h[1]*u for u in d])
    for c in (w[1],F(1,2),w[2]):
        values.extend(-c*u for u in P)
    Q=profiles([t,a,b])
    for i in range(3,7):
        for j in range(i//2+1):
            values.extend(-w[i-2*j]*u for u in Q)
    assert len(z)==len(values)==435 and min(z[135:])>=0
    return sum(u*c for u,c in zip(values,z))
def certify(key,v,z):
    x,r,t,a,l,k=[F(j,10**6) for j in v]
    b=(1-t)/2-a;s=a+b
    assert min(t,a,b)>0 and 0<x<F(637415,1000000) and -1<=r<1
    # All ordered binary assignments.
    O=[(V*s)**2-2*a*a*x*(1-x)*(1-r)]
    for h,p,q in ((1,s,t),(-1,t,s)):
        g=(V+alpha)*q-alpha*p
        u=h*(a*(1-x)-t)+g;w=h*a*x+g
        O.extend([u,w,u*w-a*a*x*(1-x),h*b+g])
    assert min(O)>0
    # A qubit dual lower bound on assignments using all labels.
    m=alpha-2*b+F(1,100000)-l
    u=a*(1-x)-b-l;w=a*x-b-m
    D=[t-l,-m,(t-l)*(-m)-k*k,u,w]
    D.extend(u*w-k*k-2*k*a*C-a*a*x*(1-x) for C in root(x*(1-x)*(1+r)/2))
    assert min(D)>0
    q=max(score(x,r,t,a,b,z,R) for R in root(x*(1-x)))
    assert q<{'next':F(-26,1000),'edge':F(-65,100000)}[key]
    print(key,"binary minimum",min(O),"ternary minimum",min(D),"score upper units 1e-10",-(-q*10**10//1))
if __name__=="__main__":
    data=json.loads(Path(__file__).with_name('coeff.json').read_text())
    for name,v in [('next',[598752,-256458,202697,315764,-69015,-86842]),
                   ('edge',[224146,-1000000,124273,416370,124171,0])]:
        certify(name,v,[F(c,10**10) for c in data[name]])
