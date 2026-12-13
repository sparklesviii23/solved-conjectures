"""Exact coefficient checks for the determinant-squared polar estimate."""
from fractions import Fraction as F
from math import comb
if not __debug__:raise RuntimeError('Assertions required')
lo=F('7.75877048314363')
hi=F('7.75877048314364')
def f(t):return t*(t-6)**2-24
assert f(lo)<0<f(hi) and 7<lo<hi<8
class K:
    """Q[T]/(T^3-12T^2+36T-24)."""
    def __init__(self,a,b=0,c=0):self.c=(F(a),F(b),F(c))
    def __add__(self,z):return K(*(u+v for u,v in zip(self.c,num(z).c)))
    __radd__=__add__
    def __neg__(self):return K(*(-x for x in self.c))
    def __sub__(self,z):return self+(-z)
    def __rsub__(self,z):return z+(-self)
    def __mul__(self,z):
        Z=num(z).c
        L=[F(0)]*5
        for i,u in enumerate(self.c):
            for j,v in enumerate(Z):L[i+j]+=u*v
        for k in (4,3):
            L[k-3]+=24*L[k];L[k-2]-=36*L[k];L[k-1]+=12*L[k]
        return K(*L[:3])
    __rmul__=__mul__
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        y=K(1)
        for _ in range(n):y=y*self
        return y
    def zero(self):return not any(self.c)
    def lower(self):return sum(u*(lo if u>0 else hi)**k for k,u in enumerate(self.c))
    def upper(self):return -(-self).lower()
def num(a):return a if isinstance(a,K) else K(a)
class Poly:
    def __init__(self,*c):self.v=[num(z) for z in c]
    def __add__(self,z):
        v=poly(z).v
        k=max(len(v),len(self.v))
        return Poly(*(a+b for a,b in zip(self.v+[K(0)]*(k-len(self.v)),v+[K(0)]*(k-len(v)))))
    __radd__=__add__
    def __neg__(self):return Poly(*(-a for a in self.v))
    def __sub__(self,z):return self+(-z)
    def __rsub__(self,z):return -self+z
    def __mul__(self,z):
        v=poly(z).v;y=[K(0)]*(len(self.v)+len(v)-1)
        for i,a in enumerate(self.v):
            for j,b in enumerate(v):y[i+j]=y[i+j]+a*b
        return Poly(*y)
    __rmul__=__mul__
    def __pow__(self,n):
        r=Poly(1)
        for _ in range(n):r=r*self
        return r
    def __call__(self,z):
        a=Poly(0) if isinstance(z,Poly) else K(0)
        for t in reversed(self.v):a=a*z+t
        return a
    def divroot(self,r):
        b=[self.v[-1]]
        for x in reversed(self.v[1:-1]):b.append(b[-1]*r+x)
        assert (b[-1]*r+self.v[0]).zero()
        return Poly(*reversed(b))
    def check(self,label,left,right,threshold=F(0)):
        v=self(Poly(left,right-left)).v
        n=len(v)-1
        b=[sum(v[j]*F(comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]
        assert all(t.lower()>threshold for t in b)
        print(label,left,right,"Bernstein lower bounds in 1e-6",[int(x.lower()*10**6) for x in b])
def poly(x):return x if isinstance(x,Poly) else Poly(x)
T=K(0,1)
m=(-T**2+10*T-16)*F(1,8)
assert (m*(T-2)-1).zero()
a=T*(T-6)*m*F(1,3)
m0=F('0.17364');a0=F('0.78985')
assert m.lower()>m0 and a.lower()>a0
c=F(1,25)
u=Poly(0,1);H=u*(u-6)*F(1,4)
A=u*(1+4*c)-T-a
B=H*(-2*c)+m
C=H**2*c-H*m+a*F(3,8)
assert (a*F(3,8)-m**2*F(25,4)).lower()>0
def check():
    assert A(F('7.36')).upper()<0 and A(F('7.6')).lower()>0
    G=(A*C-u*B**2).divroot(T).divroot(T)
    G.check('discriminant quotient',F('7.6'),9,F('0.0049'))
    K0=(u-3)**2
    (-(A*K0+u*B*12)).check('negative slope at upper endpoint',F('7.36'),F('7.6'))
    (A*K0**2+u*B*K0*24+u*C*144).check('endpoint',3,F('7.6'),F(2))
    def slack(v,r):
        return v*F(9,2)*c+(m0-c-F(1,4))+(-6*v+2*a0-3*c)*r+(-6*v+2*a0)*v*F(3,2)
    assert 2*a0-3*c-1>0
    slack(u*u*F(1,30),(5-4*u)*F(1,30)).check('small defect',0,1,F(6,10000))
    slack(u,u).check('large defect',F(1,30),F(1,6),F(6,10000))
    assert F('0.862')<lo/9<hi/9<F('0.8621')
    for Q,H0,cap in [(F(1),F('2.11'),F(7,90)),(F('0.8621'),F('1.89'),F(1,30))]:
        assert Q<H0
        z=((3*Q+H0*H0)/(2*H0)-1)**2/(4*(1-Q/H0))
        assert z*z<cap
        print("column",Q,"tangent",H0,"upper in 1e-9",int(z*z*10**9)+1,"cap",cap)
if __name__=="__main__":check()
