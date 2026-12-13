"""Exact sparse trigonometric polynomials, with two real cost factors at most."""
from math import comb,lcm
from fractions import Fraction as F
from functools import lru_cache
from itertools import product,combinations,permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-pure-anchor-trace-witness'))
import forms as O
assert __debug__
null=(0,(),(0,)*8)
# A monomial consists of an imaginary bit, a cost multi-index and four
# pairs of exponents for (sin a,cos a),(sin b,cos b),(cos h,sin h),(cos t,sin t).
@lru_cache(maxsize=None)
def reduce_power(x):
    for j in (1,3,5,7):
        if x[j]>=2:
            q=list(x);q[j]-=2
            D=dict(reduce_power(tuple(q)));q[j-1]+=2
            for y,c in reduce_power(tuple(q)):D[y]=D.get(y,0)-c
            return tuple((y,c)for y,c in D.items()if c)
    return ((x,1),)
class P:
    __slots__=('a',)
    def __init__(self,a):
        self.a=a if isinstance(a,dict) else {null:a} if a else {}
    def __add__(self,b):
        if not isinstance(b,P):b=P(b)
        d=self.a.copy()
        for k,r in b.a.items():d[k]=d.get(k,0)+r
        return P({k:r for k,r in d.items()if r})
    __radd__=__add__
    def __neg__(self):return P({k:-r for k,r in self.a.items()})
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return (-self)+b
    def __mul__(self,b):
        if not isinstance(b,P):return P({k:r*b for k,r in self.a.items()}if b else {})
        D={}
        for (i,u,p),a in self.a.items():
            for (j,v,q),c in b.a.items():
                ac=-a*c if i and j else a*c
                w=tuple(sorted(u+v))
                assert len(w)<=2
                t=tuple(x+y for x,y in zip(p,q))
                for z,d in reduce_power(t):
                    key=(i^j,w,z)
                    D[key]=D.get(key,0)+ac*d
        return P({k:v for k,v in D.items()if v})
    __rmul__=__mul__
    def __pow__(self,n):
        assert n>=0
        if n==0:return P(1)
        if n==1:return self
        q=self**(n//2)
        return q*q*self if n%2 else q*q
    def conj(self):
        return P({k:-c if k[0]else c for k,c in self.a.items()})
    def comp(self,b=0):return P({(0,v,p):c for (i,v,p),c in self.a.items()if i==b})
    def real(self):return self.comp(0)
    def imag(self):return self.comp(1)
def cc(x):return x.conj()
X=[P({(0,(k,),null[2]):1})for k in range(19)]
I=P({(1,(),null[2]):1})
sa,ca,sb,cb,h,e,v,u=[P({(0,(),tuple(int(k==i)for i in range(8))):1})for k in range(8)]
x=sa**2;y=sb**2
r=h*(v+I*u);j=h*h
def outer(a,b):
    return [x*cc(y)for x in a for y in b]
def times(a,b):
    return [u*b for u in a]
def plus(*L):
    return [sum(col)for col in zip(*L)]
def shift(A,q):
    return [z+q if i%4==0 else z for i,z in enumerate(A)]
def kron(A,B):
    n=2 if len(A)==4 else 3
    return [A[i*n+j]*B[k*2+l]for i in range(n)for k in range(2)for j in range(n)for l in range(2)]
def minors(A):
    ij=[(1,2),(2,0),(0,1)]
    return [A[3*i+k]*A[3*j+l]-A[3*i+l]*A[3*j+k]for i,j in ij for k,l in ij]
def make():
    Z=P(0)
    E=[[X[0]]+[Z]*8];planes=[];s=[X[0]]
    for i,ss,cs,w,t in [(1,sa,ca,[P(1),Z],[Z,P(1)]),(5,sb,cb,[r,e],[-e,cc(r)])]:
        a,b,c,d=X[i:i+4]
        C=c+I*d;plane=[a,C,cc(C),b]
        planes.append(plane);s.append(a+b)
        H=[cs,-ss*w[0],-ss*w[1]];T=[Z,*t]
        E.append(plus(times(outer(H,H),a),times(outer(T,T),b),times(outer(H,T),C),times(outer(T,H),cc(C))))
    k,l,m,n,o,p,g,f,y0,y1=X[9:]
    Y=[k,m+I*n,o+I*p,m-I*n,l,g+I*f,o-I*p,g-I*f,-k-l]
    C=[shift(A,-t*F(O.a0,O.D0))for A,t in zip(E,s)]
    B=[shift(plus(C[i],times(C[j],-1)),s[j]*F(O.V0,O.D0))for i,j in permutations(range(3),2)]
    L=[shift(plus(U,times(Y,-1)),-z)for U,z in zip(C,[y0,y1,-y0-y1])]
    return planes,B,L
def tests():
    D,B,L=make()
    for i in [1,5]:yield [X[i]*X[i+1]-X[i+2]**2-X[i+3]**2]
    yield kron(*D)
    yield kron(D[0],[cc(z)for z in D[1]])
    for q in D:yield times(q,X[0])
    for l,T in enumerate(B+L):
        yield minors(T)
        yield times(T,X[0])
        if l<6:
            for i in (1,2,5,6):yield times(T,X[i])
        else:
            for M in D:yield kron(T,M)
    tr=[sum(T[::4])for T in L]
    for i,k in combinations(range(3),2):yield [tr[i]*tr[k]]
    for i,k in permutations(range(3),2):yield times(L[k],tr[i])
def jacobi(q,d):
    # P_q^(0,d)(2*j-1).
    return sum(comb(q,m)*comb(q+d,q-m)*(j-1)**(q-m)*j**m for m in range(q+1))
def score():
    cap=F(637415,10**6)
    p=x*(2/cap)-1;w=y*(2/cap)-1
    t,a,b,C1,C2,d,f,M1,M2=X[:9]
    c=C1+I*C2;m=M1+I*M2
    def free(z,y,v,r,e,a,b,c):
        Q=[P(1),z]
        while len(Q)<5:Q.append(2*z*Q[-1]-Q[-2])
        A=[t*t,t*a,t*b,a*a,a*b,b*b,(c*cc(c)).real()]
        B=[y-F(1,3),v*r.real(),(1-y)*(j-F(1,2))]
        F1=[l*h for l in A for h in B]
        F1.extend(a0*b0 for a0 in (c.real()*e*v,(c*cc(r)).real()*e*(1-y))for b0 in (t,a,b))
        return sum(T*sum(a*b for a,b in zip(F1,O.coeff[k*27:k*27+27]))for k,T in enumerate(Q))
    S=free(p,y,sb*cb,r,e,a,b,c)+free(w,x,sa*ca,cc(r),-e,d,f,m)
    G,J=O.kernel();A=[t,a,b];B=[t,d,f]
    L=[r,j-F(1,2),r*r]
    R=[-e*cc(m),-2*e*(m*r).real(),-2*e*r*cc(m)]
    H=[c*e,2*e*(c*cc(r)).real(),2*e*c*r]
    T=[c*cc(m)*cc(r),2*c*(cc(m)*cc(r)**2-m*e**2),2*c*cc(m)*(2*j-1)]
    for k,g in enumerate(G):
        for i in range(4):
            for l in range(4):
                U=g[i][l]+p*g[i+4][l]+w*g[i][l+4]+p*w*g[i+4][l+4]
                V=L[k]*A[i]*B[l] if i<3 and l<3 else A[i]*R[k] if i<3 else H[k]*B[l] if l<3 else T[k]
                S-=U*V.real()
    h0=0
    for n in range(3,7):
        for q in range(n//2+1):
            k,W=J[h0];h0+=1
            assert k==n
            S-=(r**(n-2*q)).real()*jacobi(q,n-2*q)*sum(A[i]*B[l]*W[i][l]for i in range(3)for l in range(3))
    return S*F(1,10**10)
if __name__=="__main__":
    G=list(tests())
    assert len(G)==len(O.dims)
    for M,n in zip(G,O.dims):
        assert len(M)==n*n
        assert all(M[i*n+j].a==cc(M[j*n+i]).a for i in range(n)for j in range(n))
    S=score()
    print("score terms",len(S.a),"test terms",sum(len(z.a)for row in G for z in row))
    print("denominators",lcm(*(F(v).denominator for v in S.a.values())),lcm(*(F(v).denominator for t in G for z in t for v in z.a.values())))
