"""Independent real-coordinate Riemann tensor check of the frozen angular mode.
Run python3 verify.py. No symbolic or numerical dependencies.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations

# The coefficient ring Q[epsilon]/(epsilon^3).
class Jet:
    def __init__(self, a=0, b=0, c=0):
        self.v = (F(a), F(b), F(c))
    def __add__(self, other):
        y = other if isinstance(other, Jet) else Jet(other)
        return Jet(*(a + b for a, b in zip(self.v, y.v)))
    __radd__ = __add__
    def __neg__(self):
        return Jet(*(-x for x in self.v))
    def __sub__(self, other):
        return self + (-other)
    def __rsub__(self, other):
        return -self + other
    def __mul__(self, other):
        y = other if isinstance(other, Jet) else Jet(other)
        return Jet(*(sum(self.v[i]*y.v[k-i] for i in range(k+1)) for k in range(3)))
    __rmul__ = __mul__
    def inv(self):
        a,b,c = self.v
        return Jet(1/a, -b/(a*a), (b*b-a*c)/(a**3))
    def __truediv__(self, other):
        return self * (other.inv() if isinstance(other, Jet) else F(1,other))

eps = Jet(0,1)
idx = range(4)
# Coordinates (s=Re w,t=Im w,x=Re u,y=Im u).
def subsets(I):
    for k in range(len(I)+1):
        for S in combinations(range(len(I)), k):
            yield tuple(I[i] for i in S), tuple(x for i,x in enumerate(I) if i not in S)
def root(i,j):
    # Derivatives at 0 of sqrt(1+x^2+y^2) to order four.
    return {(0,0):1,(2,0):1,(0,2):1,(4,0):-3,(0,4):-3,(2,2):-1}.get((i,j),0)
def verify(ar, ai, br, bi):
    @lru_cache(None)
    def potential(I):
        # e^(2s) (1+x²+y²+2 eps sqrt(1+x²+y²) Re[e^(it)(a+b(x+iy))]).
        s,t,x,y = (I.count(i) for i in idx)
        def rotate(r,i):
            return (r,-i,-r,i)[t%4]
        base = 0 if t else {(0,0):1,(2,0):2,(0,2):2}.get((x,y),0)
        mixed = (rotate(ar,ai)*root(x,y) + x*rotate(br,bi)*root(x-1,y)
                 + y*rotate(-bi,br)*root(x,y-1))
        return Jet(2**s*base,2**(s+1)*mixed)
    def kahler(i,j,I):
        return (potential(tuple(sorted((i,j)+I))) + (-1)**(i+j)
                * potential(tuple(sorted((i^1,j^1)+I)))) / 2
    def factor(I):
        return kahler(0,0,I)/2
    @lru_cache(None)
    def g(i,j,I):
        # Differentiate g * factor = kahler.
        return (kahler(i,j,I) - sum(g(i,j,S)*factor(T) for S,T in subsets(I) if T))/factor(())
    def inv(i,j):
        # g(0) = 2 I + epsilon B + epsilon^2 C.
        return Jet(F(i==j,2),-g(i,j,()).v[1]/4,
                   -g(i,j,()).v[2]/4+sum(g(i,k,()).v[1]*g(k,j,()).v[1] for k in idx)/8)
    @lru_cache(None)
    def gamma(i,j,k):
        return (g(i,k,(j,))+g(j,k,(i,))-g(i,j,(k,)))/2
    @lru_cache(None)
    def R(i,j,k,l):
        a = (g(i,l,(j,k))+g(j,k,(i,l))-g(i,k,(j,l))-g(j,l,(i,k)))/2
        return a + sum(inv(m,n)*(gamma(i,l,m)*gamma(j,k,n)
                                   -gamma(i,k,m)*gamma(j,l,n))
                       for m,n in product(idx,repeat=2))
    for x,y in [(0,0),(1,0),(0,1),(-1,0),(0,-1),(1,1)]:
        u,v = [Jet(1),Jet(),x*eps,y*eps],[Jet(),Jet(1),-y*eps,x*eps]
        numerator = sum(u[i]*v[j]*u[k]*v[l]*R(i,j,k,l)
                        for i,j,k,l in product(idx,repeat=4)
                        if (i==0)+(j==1)+(k==0)+(l==1)>=2)
        norm = sum(u[i]*u[j]*g(i,j,()) for i,j in product(idx,repeat=2))
        H = numerator/(norm*norm)
        assert H.v == (0,0,F(br**2+bi**2,32)+F(x*x+y*y,2)), (ar,ai,br,bi,x,y,H.v)
    return 6
# Each coefficient is polynomial of total degree at most two in (ar,ai,br,bi).
# Samples at 0, ±e_j, e_j+e_k are unisolvent for that space.
samples = [(0,)*4] + [tuple((i==j)*s for i in idx) for s in (-1,1) for j in idx]
samples += [tuple(int(i in pair) for i in idx) for pair in combinations(idx,2)]
print(sum(verify(*p) for p in samples), "exact tensor tests passed")
