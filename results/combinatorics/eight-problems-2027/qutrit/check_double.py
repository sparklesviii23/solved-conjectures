"""Exact box and dual checks for the two trines and optional axis."""
from fractions import Fraction as Q
from math import isqrt
from decimal import Decimal, getcontext

getcontext().prec=35
if not __debug__: raise RuntimeError("Enable assertions")
def dec(x): return Decimal(x.numerator)/Decimal(x.denominator)
def box(x): return x if isinstance(x,I) else I(x)
def mid(x): return (x.lo+x.hi)/2
class I:
    def __init__(self,l,h=None):
        self.lo=Q(l)
        self.hi=Q(l if h is None else h)
        assert self.lo<=self.hi
    def __add__(self,y):
        y=box(y)
        return I(self.lo+y.lo,self.hi+y.hi)
    __radd__=__add__
    def __neg__(self): return I(-self.hi,-self.lo)
    def __sub__(self,y): return self+-y
    def __rsub__(self,y): return y+-self
    def __mul__(self,y):
        y=box(y)
        l=[x*z for x in [self.lo,self.hi] for z in [y.lo,y.hi]]
        return I(min(l),max(l))
    __rmul__=__mul__
    def inv(self):
        assert self.lo*self.hi>0
        return I(1/self.hi,1/self.lo)
    def __truediv__(self,y): return self*box(y).inv()
    def __rtruediv__(self,y): return self.inv()*y
    def __gt__(self,y): return self.lo>box(y).hi
    def __lt__(self,y): return self.hi<box(y).lo

def sqrt(x):
    x=box(x)
    n=10**54
    def down(y): return isqrt(y.numerator*n*n//y.denominator)
    return I(Q(down(x.lo),n),Q(down(x.hi)+1,n))

class Jet:
    def __init__(self,x,d):
        self.x=box(x)
        self.d=box(d)
    def __add__(self,y):
        if not isinstance(y,Jet): y=Jet(y,0)
        return Jet(self.x+y.x,self.d+y.d)
    __radd__=__add__
    def __mul__(self,y):
        if not isinstance(y,Jet): y=Jet(y,0)
        return Jet(self.x*y.x,self.x*y.d+self.d*y.x)
    __rmul__=__mul__
    def __neg__(self): return Jet(-self.x,-self.d)
    def __sub__(self,y): return self+-y
    def __rsub__(self,y): return y+-self
    def __truediv__(self,y): return Jet(self.x/y,self.d/y)

def eq(U,target):
    x,t,z,b,r,v,p,a,L,N=U
    J=(1+L)/2
    h=a*J
    d=J*J-L*L
    g=(x*t+z*sqrt(3)+2*x*z)/4
    return [x*x+t*t+z*z-1,t+2*z-2*r*x,x-2*(b+r)*t,
            2*x-2*(r-b)*z+sqrt(3),z*z-t*t-v+2*d*p,
            g+h*p-v*N*sqrt(2)/2,
            p-target if target is not None else N*(b*d/2+h)-v*sqrt(2)/4,
            3*a*a-1+v,L*L+2*a*a-1,N*N-1-p]

R=range(10)
def inv(J):
    W=[[mid(J[i][j]) for j in R]+[Q(i==j) for j in R] for i in R]
    for i in R:
        k=next(k for k in range(i,10) if W[k][i])
        W[i],W[k]=W[k],W[i]
        W[i]=[x/W[i][i] for x in W[i]]
        for k in R:
            if k!=i: W[k]=[x-W[k][i]*y for x,y in zip(W[k],W[i])]
    return [row[10:] for row in W]

def jac(U,target):
    return list(zip(*[[y.d for y in eq([Jet(U[i],int(i==j)) for i in R],target)] for j in R]))

def enclose(target,seed):
    c=list(map(Q,seed.split()))
    c+=[mid(sqrt(v)) for v in [(1-c[5])/3,(1+2*c[5])/3,1+c[6]]]
    grid=10**39
    for _ in range(3):
        B=inv(jac(c,target))
        f=eq(list(map(box,c)),target)
        c=[Q(round((c[i]-sum(B[i][j]*mid(f[j]) for j in R))*grid),grid) for i in R]
    rad=Q(1,10**30)
    U=[I(x-rad,x+rad) for x in c]
    J=jac(U,target)
    B=inv(J)
    f=eq(list(map(box,c)),target)
    for i in R:
        G=[int(i==j)-sum(B[i][k]*J[k][j] for k in R) for j in R]
        assert sum(max(abs(e.lo),abs(e.hi)) for e in G)<Q(1,2)
        u=sum(B[i][k]*f[k] for k in R)
        assert -rad/2<u<rad/2
    print('target',target)
    for j in (5,6):
        print('vp'[j-5],dec(U[j].lo),dec(U[j].hi))
    return U

def check(U):
    x,t,z,b,r,v,p,a,L,N=U
    J=(1+L)/2
    h=a*J
    d=J*J-L*L
    g=(x*t+z*sqrt(3)+2*x*z)/4
    M=b*(1+z*z-t*t)+4*g
    y=J/a-(b*J+a)/L
    s=M-2*b*J*J-4*h-y*L*L
    assert min(u.lo for u in U[:6]+U[7:])>0 and v<1 and r>b and y>0
    assert r-1/(4*(r+b))-1/(r-b)>0
    assert M>b+2 and M>2*b+sqrt(2) and M>(4*b+7)/3
    assert M>3*s+y and M>2*s+y+b+1 and M>b+s+y+1/y
    # Matrices indexed by the axis and the two wings.
    U0=[[L,-a,-a],[a,J,J-1],[a,J-1,J]]
    W=[[[s+y,0,0],[0,s,0],[0,0,s]],[[0,1,0],[1,b,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,b]]]
    Y=[[sum(W[k][i][l]*U0[k][l]*U0[k][j] for k in range(3) for l in range(3))
       for j in range(3)] for i in range(3)]
    for k in range(3):
        i,j=[l for l in range(3) if l!=k]
        D=lambda i,j:Y[i][j]-W[k][i][j]
        assert D(i,i)>0 and D(i,i)*D(j,j)-D(i,j)*D(j,i)>0
    return d

for target,seed in [(Q(0),'.40463 .06187 .912385 .938646 2.331319 .828619 0'),
                    (Q(3,25),'.422541 .070029 .903634 .795457 2.221439 .825403 .12'),
                    (None,'.447789 .083340 .890247 .605364 2.081151 .823714 .329514')]:
    U=enclose(target,seed)
    d=check(U)
    if target==0: assert (U[5]-Q(".79313"))/3>U[5]*Q(".01427")
    if target is None:
        x,t,z,b,r,v,p,a,L,N=U
        assert 0<p<1 and a*L>v/4 and a<2*L
        X=sqrt(1-v-2*t*t+2*d*I(0,1))
        Z=sqrt(v+t*t-2*d*I(0,1))
        assert X>0 and Z>0 and d>0
        assert v/4>d*d*((t+2*Z)/(X*X*X)+(sqrt(3)+2*X)/(Z*Z*Z)+4/(X*Z))
print('All three root boxes, basis bounds and the curvature inequality passed.')
