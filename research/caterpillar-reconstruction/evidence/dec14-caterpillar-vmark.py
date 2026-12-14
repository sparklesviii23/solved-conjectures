# Exact jets in Q(sqrt5) and verification for vmark.md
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

def diag(t,i,j):return pair(vec[1,i],apply(t,vec[1,j]))
for i,j in permutations(range(3),2):
    d=a[i]-a[j]; c=C[i]-C[j]
    for t in range(3):
        A=diag(t,i,i)*C[i];B=diag(t,j,j)*C[j]
        H=diag(t,i,j)/(A*B).root()
        assert H[0]==H[1]==zero
        L=(A/B).log()
        assert (L[1],L[2])==(d*slope[t],c*[-Q(2,3),Q(188,9),Q(386,9)][t])
        assert H[2]==[Q(4,3),zero,-Q(8,9)][t]
        assert H[3]*d==c*[-Q(988,9),zero,Q(2276,27)][t]
print('Four-color signed singleton switch jets, exact Q(sqrt(5)):',6*3)
from fractions import Fraction as F
T=F(-1,3)
def energy(A,end=False):
    E=sum(x*y*T**abs(i-j) for i,x in enumerate(A) for j,y in enumerate(A))
    if end:E-=sum(x*T**i for i,x in enumerate(A))
    return E
ints=set()
for D in range(4):
    for A in product(range(-1,3),repeat=D+1):
        if not A[0] or not A[-1]: continue
        if D>=2 and 3*D-3-(3*(D-1)//2)+(A[0]==-1)+(A[-1]==-1)>4:continue
        W=energy(A)
        cost=sum(x*x for x in A)
        if cost>=10: continue
        nu=[0] if sum(A)%2==0 else [1,3] if sum(A)%4==1 and cost>3 else [1]
        for n in nu:
            if W-n>2: continue
            assert W>=n and ((W==n)==(D==0 and abs(A[0])==1))
            ints.add(27*(W-n))
assert ints=={0,24,32,34,36,40,42,48,50,52}
print('Interior 27-gaps', sorted(map(int,ints)))
ends={}
for a,b in product(range(4),range(1,3)):
    E=energy((a,b),True)-(a+b)%2
    if E<=1:ends[a,b]=27*E
assert ends=={(0,1):9,(1,1):18,(2,1):27}
print('Two-site end 27-gaps', {a:int(b) for a,b in ends.items()})
from itertools import combinations_with_replacement
for k in [1,2]:
    for l in range(3):
        for comb in combinations_with_replacement(ints-{0},l):
            assert sum(comb)!=k*27
            if k==1:
                for end in ends.values():
                    if sum(comb)+end==27:assert not comb and end==27
print('No other compensations')
