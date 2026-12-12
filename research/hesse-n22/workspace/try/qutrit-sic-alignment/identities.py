"""Independent exact Laurent identities used in the four-ray reduction."""
from itertools import permutations, combinations
from fractions import Fraction as F
if not __debug__:raise ValueError('Run without -O')
N=6 # i, z, z1, z3, p, t  (i^2=-1, z,z1,z3 unitary)
class L(dict):
    def __init__(self,a):
        if not isinstance(a,dict):a={(0,)*N:a}
        super().__init__((k,F(v)) for k,v in a.items() if v)
    def __add__(a,b):
        d=a.copy()
        for k,w in L(b).items():d[k]=d.get(k,0)+w
        return L(d)
    __radd__=__add__
    def __neg__(a):return L({k:-w for k,w in a.items()})
    def __sub__(a,b):return a+-b
    def __rsub__(a,b):return b+-a
    def __mul__(a,b):
        d={}
        for j,v in a.items():
            for k,w in L(b).items():
                e=tuple(r+s for r,s in zip(j,k))
                f=(e[0]%2,)+e[1:]
                d[f]=d.get(f,0)+(-1)**(e[0]//2)*v*w
        return L(d)
    __rmul__=__mul__
    def __pow__(a,n):
        if n==0:return L(1)
        return a**(n-1)*a
    def bar(a):
        return L({(i,-z,-u,-v,p,t):(-1)**i*w for (i,z,u,v,p,t),w in a.items()})
    def re(a):return (a+a.bar())*F(1,2)
    def im(a):return (a-a.bar())*(-I)*F(1,2)
def prod(xs):
    a=L(1)
    for x in xs:a=a*x
    return a
I,z,z1,z3,p,t=[L({tuple(int(i==j) for j in range(N)):1}) for i in range(N)]
x=z.re();s=z.im()
w=2-z.bar()
A=5-4*x
assert w*w.bar()==A
z2=(z*z1*z3).bar()
Z=[z1,z2,z3];u=sum(Z)
G=[[L(2 if i==j else 1) for i in range(4)] for j in range(4)]
G[0][2]=z
G[1][3]=z3
G[2][3]=z1*z3
for i,j in combinations(range(4),2):G[j][i]=G[i][j].bar()
def phase(i,j,k):return G[i][j]*G[j][k]*G[k][i]
assert phase(0,1,2)==z.bar()
assert Z==[phase(1,2,3),phase(2,0,3),phase(0,1,3)]
def det(M):
    n=len(M)
    return sum((-1)**sum(a>b for a,b in combinations(r,2))*prod(M[i][r[i]] for i in range(n))
               for r in permutations(range(n)))
assert det(G)==2*(u*w.bar()).re()-A
print('oriented phases and four-ray determinant PASS')
fa=(z*u-z**2).im()
fb=(u-z.bar()).im()
assert prod(2*x-2*y.re() for y in Z)==4*fa*fb
def disc(u):return 27-18*u*u.bar()+8*(z*u**3).re()-(u*u.bar())**2
assert disc(u)==prod((j-k)*(j-k).bar() for j,k in combinations(Z,2))
Y=w*(p+I*t)
assert (z*Y-z**2).im()==(2*x-1)*(t-s)+2*s*(p-F(1,2))
assert (Y-z.bar()).im()==(2-x)*t+(p+1)*s
print('extreme phase product and discriminant PASS')
C=14*x-2*x**2-11
D=2*(1+x)*s
K=46*x-4*x**2-F(43,4)
assert z*w**3==C+I*D
assert disc(w*(F(1,2)+I*t))==(F(3,4)-t**2)*(A**2*t**2-8*D*t+K)
def dp(a):
    d={}
    for (i,j,k,l,m,n),v in a.items():
        if m:d[(i,j,k,l,m-1,n)]=m*v
    return L(d)
assert dp(disc(Y))==-36*A*p-4*A**2*p*(p**2+t**2)+24*C*(p**2-t**2)-48*D*p*t
print('quadratic factor and derivative PASS')
# z1 as a formal tau with tau^2=tau-1. Clear negative powers by tau^6=1.
def sixth(a):
    d={}
    for (i,j,k,l,m,n),v in a.items():
        r=k%6
        for g,b in enumerate([(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)][r]):
            f=i,j,g,l,m,n
            d[f]=d.get(f,0)+b*v
    return L(d)
tau=z1
assert not sixth((p-tau)**2*(p+tau*z.bar())-
                 (p**3-w*tau*p**2+z.bar()*(w*tau).bar()*p-z.bar()))
r=tau*w+z.bar()*w.bar()
assert not sixth(r*r.bar()-3*(z-tau)*(z-tau).bar())
print('reference roots and perturbation coefficient PASS')
