# Exact jets in Q(sqrt5) and verification for returnasym.md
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
def pair(u,v):return sum(u)*sum(v)/3-dot(u,v)
def apply(c,v):
    t=[a*b for a,b in zip(G[c],v)]
    return [sum(t)-y for y in t]
x=[J([Q(2*j-3,2)**k/Q(factorial(k)) for k in range(sz)]) for j in range(4)]
V=[(sum(x)-y)/3 for y in x]
G=[[a*v**c for a,v in zip(x,V)] for c in range(3)]
a=[zero,K.from_sympy(sqrt(5)/2),K.from_sympy(-sqrt(5)/2)]
C=[Q(9,80),Q(1,10),Q(1,10)]
slope=[one,Q(2,3),Q(1,3)]
curve=[-one,Q(188,9),Q(383,9)]
vec,lam={},{}
for s,i in product(range(3),repeat=2):
    def v(w):return [(g-1-Z*w).drop().rec() for g in G[s]]
    def sec(w):return sum(v(w))+3*Z/(1+Z*w)
    w=J(slope[s]*a[i])
    assert sec(w)[0]==zero
    derivative=(sec(w+Z)-sec(w))[1]
    for k in range(1,sz-1):
        w-=Z**k*(sec(w)[k]/derivative)
        assert sec(w)[k]==zero
    u=v(w)
    lam[s,i]=-1-Z*w
    norm=((1+Z*w)/C[i]/dot(u,[g*y for g,y in zip(G[s],u)])).root(slope[s])
    vec[s,i]=[y*norm for y in u] # actual psi/(imag*sqrt(C_i))
catalog={(0,1):(Q(-2),Q(1016,9)),(1,0):(Q(4,3),-Q(1888,9)),
         (1,2):(-Q(28,9),Q(6016,27))}
def turn(s,i,j):return -pair(vec[s,i],vec[1-s,j])
def mot(s,t,i,j):return -pair(vec[s,i],apply(t,apply(t,vec[s,j])))
for i,j in permutations(range(3),2):
    d=a[i]-a[j]; c=C[i]-C[j]
    for s in range(3):
        L=(lam[s,i]/lam[s,j]).log()
        assert (L[1],L[2])==(d*slope[s],c*curve[s])
    for s in range(2):
        H=turn(s,i,j)
        assert H[1]*d==Q(1-2*s)
        if i==0:
            assert H[2]*d==H[1]*c*[-Q(293,3),-Q(102)][s]
    for s,t in catalog:
        rho,kappa=catalog[s,t]
        A=mot(s,t,i,i)*C[i];B=mot(s,t,j,j)*C[j]
        H=mot(s,t,i,j)/(A*B).root()
        assert H[0]==H[1]==zero
        assert H[2]==rho
        assert H[3]*d==c*kappa
        L=(A/B).log()
        assert L[1]==Q(2)*slope[t]*d
        assert L[2]==(Q(2)*curve[t]-Q(2,3))*c
print("Exact Q(sqrt5) jets on six ordered mode pairs: 18 phases, 12 turns, 18 returns")
