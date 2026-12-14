# Exact finite coefficient checks in Q(sqrt(5)) and Q(sqrt(7))
from sympy import QQ,sqrt
from itertools import product, permutations
from math import factorial
K=QQ.algebraic_field(sqrt(5))
Q=lambda i,j=1: K.convert(QQ(i,j))
one,zero=Q(1),Q(0)
sz=6
def val(x):
    if isinstance(x,int): return Q(x)
    return x
class J(tuple):
    def __new__(cls,x):
        if not isinstance(x,(list,tuple)):
            x=[x]
        return tuple.__new__(cls, tuple(map(val,x))+(zero,)*(sz-len(x)))
    def __add__(x,y):
        if not isinstance(y,J):y=J(y)
        return J([a+b for a,b in zip(x,y)])
    __radd__=__add__
    def __neg__(x):
        return J([-a for a in x])
    def __sub__(x,y):
        return x+(-y)
    def __rsub__(x,y):
        return (-x)+y
    def __mul__(x,y):
        if not isinstance(y,J):return J([a*val(y) for a in x])
        return J([sum((x[i]*y[n-i] for i in range(n+1)),zero) for n in range(sz)])
    __rmul__=__mul__
    def __pow__(x,n):
        v=J(1)
        for i in range(n):v*=x
        return v
    def rec(x):
        y=[one/x[0]]
        for i in range(1,sz):
            y.append(-y[0]*sum((x[k]*y[i-k] for k in range(1,i+1)),zero))
        return J(y)
    def __truediv__(x,y):
        return x*(y.rec() if isinstance(y,J) else one/val(y))
    def root(x,a=one):
        assert a*a==x[0]
        y=J(a)
        for i in range(1,sz):
            y+=Z**i*((x-y*y)[i]/(Q(2)*a))
        return y
    def log(x):
        assert x[0]==one
        t=x-1
        return t-t*t/2+t**3/3
    def drop(x):
        assert x[0]==zero
        return J(x[1:])
Z=J((0,1))
def dot(u,v):return sum((x*y for x,y in zip(u,v)),J(0))
def pair(u,v):return sum(u)*sum(v)/p-dot(u,v)
def apply(c,v):
    t=[a*b for a,b in zip(G[c],v)]
    return [sum(t)-y for y in t]

for p in (3,2):
    K=QQ.algebraic_field(sqrt(5 if p==3 else 7))
    one,zero=Q(1),Q(0)
    Z=J((0,1))
    if p==3:
        gam=[Q(2*j-3,2) for j in range(4)]
        a=[zero,K.from_sympy(sqrt(5)/2),K.from_sympy(-sqrt(5)/2)]
        C=[Q(9,80),Q(1,10),Q(1,10)]
    else:
        gam=[Q(3*j-4,3) for j in [0,1,3]]
        a=[K.from_sympy(sqrt(7)/3),K.from_sympy(-sqrt(7)/3)]
        C=[Q(7,27)+Q(20,27)/(Q(6)*t) for t in a]
    x=[J([g**k/Q(factorial(k)) for k in range(sz)]) for g in gam]
    V=[(sum(x)-y)/p for y in x]
    G=[[xx*v**t for xx,v in zip(x,V)] for t in range(4)]
    vec={}
    for i in range(p):
        def v(w):return [(g-1-Z*w).drop().rec() for g in G[1]]
        def sec(w):return sum(v(w))+p*Z/(1+Z*w)
        slope=Q(p-1,p)
        w=J(slope*a[i])
        assert sec(w)[0]==zero
        derivative=(sec(w+Z)-sec(w))[1]
        for k in range(1,sz-1):
            w-=Z**k*(sec(w)[k]/derivative)
            assert sec(w)[k]==zero
        u=v(w)
        norm=((1+Z*w)/C[i]/dot(u,[g*y for g,y in zip(G[1],u)])).root(slope)
        vec[i]=[y*norm for y in u] # psi/(imag*sqrt(C_i))
        E=sum(vec[i])/p
        assert E[0]==zero and E[1]==-slope
        if p==3: assert E[2]==E[1]*Q(-32,75)*a[i]
    def diag(t,i,j):return pair(vec[i],apply(t,vec[j]))
    for i,j in permutations(range(p),2):
        d=a[i]-a[j]; c=C[i]-C[j]
        if p==3: assert c==-d*(a[i]+a[j])/Q(100)
        else: assert d*d==Q(6)*(C[i]+C[j]) and c!=zero
        for t in range(4):
            e=t-1
            A=diag(t,i,i)*C[i];B=diag(t,j,j)*C[j]
            H=diag(t,i,j)/(A*B).root(one)
            assert H[0]==H[1]==zero
            L=(A/B).log()
            if p==3:
                rho=Q(2*e*(e-5),9)
                kappa=Q(-4*e*(25*e**2+258*e-1990),81)
                b=Q(2*(e**2+98*e+94),9)
            else:
                rho=Q(e*(3*e-17),16)
                kappa=rho*Q(5,2)
                b=Q((e+1)*(3*e-10),8)
            assert L[1]==d*Q(p-1-e,p)
            assert L[2]==c*b
            assert H[2]==Q(4-p)*rho
            assert H[3]*d==Q(4-p)*c*kappa
    print('jet audit ok, p=',p)
from sympy import Matrix, symbols, Rational as R, expand, Poly
r,s=symbols("r s")
rho=lambda u:2*u*(u-5)*R(1,9)
sig=lambda u:u*(3*u-17)*R(1,16)
kap=lambda u:-4*u*(25*u**2+258*u-1990)*R(1,81)
D=Matrix([[rho(r),rho(s),0],[3*sig(r),3*sig(s),sig(s)-sig(r)],[kap(r),kap(s),R(100,3)*(rho(r)-rho(s))]])
u,v=r-5,s-5
B=3*u*v*(u+v)+13*u*v-27*(u+v)-141
print("det ratio",D.det().factor())
assert expand(D.det()-R(25,1458)*r*s*(r-s)**2*B)==0
roots=[(a,b) for a in range(-1,10) if a!=0 for b in Poly(B.subs(r,a),s).ground_roots() if b.is_integer and b>a and b!=0]
assert roots==[(-1,4)]
X=D.subs({r:-1,s:4})
assert X.rank()==2 and X*Matrix([R(-4,3),-2,1])==Matrix([0,0,0])
for t in range(-1,3):
    print("hidden",t,5-t,27*(kap(5-t)-kap(t))/100,27*rho(t)/6)
