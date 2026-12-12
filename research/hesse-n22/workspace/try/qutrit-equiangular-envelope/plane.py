"""Cubic-field verification of the matrix envelope on every equiangular triple."""
from fractions import Fraction as F
from math import comb
from itertools import product
if not __debug__:
    raise RuntimeError("Enable assertions")

# Number field Q[c], 8c^3 = 6c+1, 0.939 < c < 0.940.
def root(z):return 8*z**3-6*z-1
lo,hi=F(939,1000),F(940,1000)
for _ in range(110):
    mid=(hi+lo)/2
    if root(mid)>0:hi=mid
    else:lo=mid
assert root(lo)<0<root(hi) and lo>F(9,10)

class K:
    def __init__(self,a=0,b=0,c=0):
        self.v=(F(a),F(b),F(c))
    def __repr__(self):return 'K'+str(tuple(str(z) for z in self.v))
    def __bool__(self):return any(self.v)
    def __neg__(self):return K(*(-z for z in self.v))
    def __add__(self,x):
        if isinstance(x,P):return NotImplemented
        return K(*(a+b for a,b in zip(self.v,num(x).v)))
    __radd__=__add__
    def __sub__(self,x):return self+(-x)
    def __rsub__(self,x):return x+(-self)
    def __mul__(self,x):
        if isinstance(x,P):return NotImplemented
        z=[0]*5
        for i,j in product(range(3),repeat=2):z[i+j]+=self.v[i]*num(x).v[j]
        for j in (4,3):
            z[j-3]+=z[j]/8;z[j-2]+=3*z[j]/4
        return K(*z[:3])
    __rmul__=__mul__
    def __pow__(self,n):
        assert n>=0
        z=K(1)
        for _ in range(n):z=z*self
        return z
    def inv(self):
        basis=[K(1),K(0,1),K(0,0,1)]
        m=[[(self*x).v[j] for x in basis]+[F(j==0)] for j in range(3)]
        for j in range(3):
            k=next(i for i in range(j,3) if m[i][j])
            m[k],m[j]=m[j],m[k]
            m[j]=[z/m[j][j] for z in m[j]]
            for i in range(3):
                if i!=j:m[i]=[x-m[i][j]*y for x,y in zip(m[i],m[j])]
        b=K(*(r[-1] for r in m))
        assert not self*b-1
        return b
    def __truediv__(self,x):return self*num(x).inv()
    def __rtruediv__(self,x):return self.inv()*x
    def lb(self):return sum(min(z*lo**i,z*hi**i) for i,z in enumerate(self.v))
def num(x):return x if isinstance(x,K) else K(x)

class P:
    def __init__(self,*v):
        self.v=list(map(num,v))
        while self.v and not self.v[-1]:self.v.pop()
    def __repr__(self):return repr(self.v)
    def __getitem__(self,j):return self.v[j] if j<len(self.v) else K()
    def __bool__(self):return bool(self.v)
    def __add__(self,x):
        y=poly(x)
        return P(*(self[j]+y[j] for j in range(max(len(self.v),len(y.v)))))
    __radd__=__add__
    def __neg__(self):return P(*[-a for a in self.v])
    def __sub__(self,x):return self+(-x)
    def __rsub__(self,x):return x+(-self)
    def __mul__(self,x):
        y=poly(x)
        t=[0]*(len(self.v)+len(y.v))
        for i,a in enumerate(self.v):
            for j,b in enumerate(y.v):t[i+j]+=a*b
        return P(*t)
    __rmul__=__mul__
    def __truediv__(self,x):return self*num(x).inv()
    def __pow__(self,n):
        assert n>=0
        z=P(1)
        for _ in range(n):z=z*self
        return z
    def __call__(self,z):
        w=K()
        for a in self.v[::-1]:w=w*z+a
        return w
    def deriv(self):return P(*(j*a for j,a in enumerate(self.v) if j))
    def exact(self,b):
        r=self;q=P()
        while len(r.v)>=len(b.v):
            f=P(*([0]*(len(r.v)-len(b.v))+[r.v[-1]/b.v[-1]]))
            r=r-f*b;q=q+f
        assert not r and not self-q*b
        return q
def poly(t):return t if isinstance(t,P) else P(t)
def positive(name,p):
    # Bernstein coefficients on [1/2,1], then midpoint bisection if necessary.
    a=p(P(F(1,2),F(1,2)))
    n=len(a.v)-1
    assert n>=0
    values=[sum(a[k]*F(comb(j,k),comb(n,k)) for k in range(j+1)) for j in range(n+1)]
    def prove(v,d):
        lower=min(t.lb() for t in v)
        if lower>0:return 1,lower
        assert d<15,(name,d,lower)
        L=[v[0]];R=[v[-1]]
        while len(v)>1:
            v=[(x+y)*F(1,2) for x,y in zip(v,v[1:])]
            L.append(v[0]);R.append(v[-1])
        a,b=prove(L,d+1);c,e=prove(R[::-1],d+1)
        return a+c,min(b,e)
    nodes,m=prove(values,0)
    print(name,"degree",n,"intervals",nodes,"lower bound in billionths",int(m*10**9))
c=K(0,1)
a=(5-4*c)/18
r=P(0,1);t=4*r**3-3*r
x=F(1,2)
assert not t(c)-x
g=F(31,4);eps=F(1,7500)
A=4*(1-r)/9-a
B=P(F(1,9)-a)
def aligned(z,f):
    # (1+t)(l+m(t-1/2)) multiplied by z matches f and the derivative f'+gf.
    d=(1+t)*z
    l=f(c)/d(c)
    m=(f.deriv()(c)+g*f(c)-d.deriv()(c)*l)/(d(c)*t.deriv()(c))
    return P(1,1)*P(l-m*x,m)
U=aligned(P(1),A)
V=aligned(P(1),B)
W=aligned(1+2*r,P(F(-4,9)))
L=-F(9,4)*(1+2*r)*W(t)
assert not L(c)-1 and not L.deriv()(c)-g
u2=W[2]
p2=(u2-2*U[2])/2
pm=(V[2]-u2)/2
u1=W[1]-2*p2+2*pm
p1=u1-pm-2*U[1]
p0=V[1]-u1-p2
u0=2*U[0]+p0-p2
u=P(u0,u1,u2)
def run():
    y=P(0,1)
    assert not 2*U-(u-p0-(p1+pm)*y-p2*(2*y*y-1))
    assert not V-(u+p1+(p0+p2)*y+pm*(2*y*y-1))
    assert not W-(u-p0+p1+(p2-pm)*(1+2*y))
    assert not U(-1) and not V(-1) and not W(-1)
    assert not 6*(7*u0+2*u1+F(5,2)*u2)+2*(-3*p0+12*p1-6*pm+6*p2)
    print('cubic identities, interpolation and conditional sum verified')
    for name,value,bound in zip(['u0','u1','u2','p0','p1','pm','p2'],
                                [u0,u1,u2,p0,p1,pm,p2],[106,151,27,149,64,19,36]):
        assert (F(bound,1000)-value).lb()>0 and (F(bound,1000)+value).lb()>0
    print('absolute coefficient bounds in thousandths',106,151,27,149,64,19,36)
    J=(1+t)*(t-x)**2
    assert not (U+V)(x)
    positive('trace control',F(3,50)-(U+V).exact(1+y)(4*r-3))
    h=F(3,100)*(r-x)
    weight=L-h*J
    reduced=weight.exact(1+t)
    positive('weight lower',reduced-F(1,4))
    positive('weight upper',F(4,5)-reduced)
    H=(1+t)*(r-c)**2
    f=(t-x).exact(r-c)
    assert not J-H*f*f
    d=(U(t)-weight*A-eps*J).exact(H)
    e=(V(t)-weight*B-eps*J).exact(H)
    offsq=h*h*f**4*(4*(1-r)/81)
    positive('first diagonal',d)
    positive('second diagonal',e)
    positive('determinant',d*e-offsq)
    print('PASS')
if __name__=="__main__":run()
