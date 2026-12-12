"""Outward checks of the balanced polynomial on Two-Trine. Interval and reference setup from qutrit-interpolation-stress/two.py."""
from math import isqrt
if not __debug__:raise ValueError('run without -O')
S=10**30
class A:
    def __init__(self,l,h=None):
        if h is None:self.l=self.h=l*S
        else:self.l,self.h=l,h
        assert type(self.l) is type(self.h) is int and self.l<=self.h
    def __add__(a,b):
        b=r(b)
        return A(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __neg__(a):return A(-a.h,-a.l)
    def __sub__(a,b):return a+-b
    def __rsub__(a,b):return b+-a
    def __mul__(a,b):
        b=r(b)
        p=[u*v for u in (a.l,a.h) for v in (b.l,b.h)]
        return A(min(p)//S,-(-max(p)//S))
    __rmul__=__mul__
    def inv(a):
        assert a.l*a.h>0
        return A(S*S//a.h,-(-S*S//a.l))
    def __truediv__(a,b):return a*r(b).inv()
    def __rtruediv__(a,b):return b*a.inv()
    def __repr__(a):return str((a.l,a.h))
def r(a):return a if isinstance(a,A) else A(a)
def root(a):
    a=r(a)
    return A(isqrt(S*a.l),isqrt(S*a.h)+1)
def bound(name,a,l,h):
    print(name,a)
    assert l*S<10**6*a.l<=10**6*a.h<h*S
class C:
    def __init__(self,x,y=0):self.x,self.y=r(x),r(y)
    def __add__(a,b):
        b=z(b)
        return C(a.x+b.x,a.y+b.y)
    __radd__=__add__
    def __neg__(a):return C(-a.x,-a.y)
    def __sub__(a,b):return a+-b
    def __mul__(a,b):
        b=z(b)
        return C(a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x)
    __rmul__=__mul__
    def conj(a):return C(a.x,-a.y)
    def norm(a):return a.x*a.x+a.y*a.y
def z(t):return t if isinstance(t,C) else C(t)
print('integer interval endpoints with divisor',S)
def f(t):return t*(t-6*S)**2-24*S**3
l,h=7*S,8*S
while h-l>1:
    d=(l+h)//2
    if f(d)>0:h=d
    else:l=d
assert f(l)<=0<f(h)
T=A(l,h)
L=root(T);m=(T-3)/2;n=root(A(3)/8)
c=A(8)/3/(n-L*m)
a=-L*n*c;b=(m-T)*c
x=1/root(3)
D0=A(2)/3
k=3+x
s=2*k-A(4)/3
q=(s-root(s*s-4*k*k/3))/(2*k*k)
assert q.l>0 and (1-k*q).l>0
alpha=(9-T)/18
R0=(b+2*c,a-D0*c)
R2=((a+b+c)/2,)*2
def plane(p,w):
    return ((p+w/x)/D0,-w/x)
p=1/(2*root(1+x));w=root(1-2*q)/(2*root(1-x))
S0=plane(p+w,p-w)
g=root(q/(1-x))
S2=plane(g,-g)
U0=(root(q)/(2*D0),)*2
U2=(root(1-2*q)/(2*D0),)*2
def dot(y,v):return sum(u.conj()*w for u,w in zip(y,v))
def plus(*values):return [sum(t) for t in zip(*values)]
def mul(v,k):return [u*k for u in v]
def mix(V,e):return plus(*(mul(v,t) for v,t in zip(V,e)))
def project(i):return [C(int(j==i)) for j in range(3)]
w3=C(A(-1)/2,root(3)/2)
z0=1/root(3);z1=root(A(2)/3)
V=[[C(z0),C(z1),C(0)],[C(z0),w3*z1,C(0)],[C(z0),C(0),C(z1)]]
Y=[[C(z1),C(-z0),C(0)],[C(z1),w3*(-z0),C(0)],[C(z1),C(0),C(-z0)]]
G=[[dot(v,u) for v in V] for u in V]
pairs=[(0,1),(0,2),(1,2)]
X={(i,j):G[j][i].norm()-A(1)/4 for i,j in pairs}
D=A(4)/9
s2=3-sum(G[j][i].norm() for i,j in pairs)
E=[mix(V,plus(mix(G,u),mul(u,-3),mul(project(i),s2))) for i,u in enumerate(G)]
J=[mul(v,D) for v in V]
K=[mix(J,u) for u in G]
S1=plane(p-w,p+w)
def raw():
    B=[plus(mul(E[h],a),mul(J[h],b),mul(K[h],c)) for h in range(3)]
    for i,j in pairs:
        k=3-i-j
        t=3*X[i,j]-A(9)/5*sum(X.values())
        def vec(l,e):
            return mul(plus(mul(J[l],e[0]),mul(E[l],e[1])),t)
        for h in range(3):B[h]=plus(B[h],mul(vec(h,R2 if h==k else R0),-1))
        for h,o in [(i,j),(j,i)]:
            for sign in (-1,1):
                M=[None]*3
                for l,d0 in enumerate([h,o,k]):
                    M[d0]=plus(vec(h,[S0,S1,S2][l]),mul(vec(k,U2 if l==2 else U0),sign if not l else -sign))
                yield M,A(1)/4
    yield B,A(1)
def cofactor(x,y):
    return [(x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3]).conj() for i in range(3)]
def norm(v):return sum(u.norm() for u in v)
def balance(M):
    a0=sum(norm(v) for v in M)/3
    H=[plus(mix(M,[v[j].conj() for v in M]),mul(project(j),-a0)) for j in range(3)]
    tau=sum(norm(v) for v in H)
    trace=2*a0*a0+13*tau/42
    total=0
    for i,y in enumerate(Y):
        u=M[i]
        h=mix(H,y)
        d=cofactor(M[(i+1)%3],M[(i+2)%3])
        g=norm(u)-a0
        gg=norm(plus([dot(v,u) for v in M],mul(project(i),-a0)))
        slack=(8*tau*norm(y)-7*norm(h)-7*gg*norm(y)+2*g*dot(y,h).x)/21
        total+=a0*dot(y,u).norm()+dot(y,d).norm()+slack
    return trace,total
mass=cost=0
for Z,weight in raw():
    volume,loss=balance(Z)
    mass+=weight*volume
    cost+=weight*loss
assert mass.l>0
print('mass',mass)
print('direct cost',cost)
print('normalized loss',cost/mass-3*alpha)
print('legal binary loss',1-root(A(2)/3)-3*alpha)
bound('first split loss',cost/mass-3*alpha,70874,70875)
bound('winning binary',1-root(A(2)/3)-3*alpha,-24000,-23000)
theta=A(21)/50
d=root(1-theta*theta)
one=root(A(2)/3)*d-A(1)/2
two=root(A(2)/3)*theta-d/root(3)
ell=(one*one+A(1)/12+two*two)/3
ell_perp=theta*theta/3
bound('other trine direction',ell_perp,58799,58801)
bound('in trine direction',ell,58060,58061)
assert ell.h<ell_perp.l and ell_perp.h<q.l<q.h<alpha.l
assert (1-3*ell_perp-A(2059)/2500).l<=0<=(1-3*ell_perp-A(2059)/2500).h
bound('flagged visibility',1-3*q,798452,798453)
assert (alpha-q).l>0
print('PASS')
