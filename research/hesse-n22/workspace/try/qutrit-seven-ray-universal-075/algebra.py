"""Small exact Hermitian matrices in Q(sqrt(-3)); no third-party imports."""
from fractions import Fraction as F
from math import isqrt
class C:
    __slots__=('a','b')
    def __init__(self,a=0,b=0):self.a,self.b=F(a),F(b)
    def __add__(self,o):
        if not isinstance(o,C):o=C(o)
        return C(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return C(-self.a,-self.b)
    def __sub__(self,o):return self+-o
    def __rsub__(self,o):return o+-self
    def __mul__(self,o):
        if not isinstance(o,C):return C(self.a*o,self.b*o)
        return C(self.a*o.a-3*self.b*o.b,self.a*o.b+self.b*o.a)
    __rmul__=__mul__
    def bar(self):return C(self.a,-self.b)
    def norm2(self):return self.a**2+3*self.b**2
    def __eq__(self,o):
        if not isinstance(o,C):o=C(o)
        return (self.a,self.b)==(o.a,o.b)
def roots(x):
    x=F(x);scale=10**14;n=isqrt(x.numerator*scale**2//x.denominator)
    a,b=F(n,scale),F(n+1,scale)
    assert a*a<=x<b*b
    return a,b
def adj(A):return [[v.bar() for v in x] for x in zip(*A)]
def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def sub(A,B):return add(A,sc(B,-1))
def sc(A,k):return [[v*k for v in row] for row in A]
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def eye(k=1):return [[C(k*int(i==j)) for j in range(3)] for i in range(3)]
def tr(A):
    x=sum(A[i][i] for i in range(3));assert x.b==0;return x.a
def outer(z):return [[a*b.bar() for b in z] for a in z]
def proj(z):
    M=outer(z);return sc(M,1/tr(M))
def inner(u,A):
    v=mul([list(map(C.bar,u))],mul(A,[[x] for x in u]))[0][0]
    assert v.b==0;return v.a
def frob(A):return roots(sum(x.norm2() for row in A for x in row))[1]
def pd(A):
    assert A==adj(A)
    a,b,c=(A[i][i].a for i in range(3));x,y,z=A[0][1],A[0][2],A[1][2]
    return a>0 and a*b>x.norm2() and a*b*c+2*(x*z*y.bar()).a>a*z.norm2()+b*y.norm2()+c*x.norm2()
def matrix(rec,S):
    return [[C(F(x,S),F(y,S)) for x,y in row] for row in rec]
def cross(a,b):return [(a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3]).bar() for j in range(3)]
