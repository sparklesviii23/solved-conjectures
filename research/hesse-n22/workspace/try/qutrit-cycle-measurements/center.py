"""Arithmetic of the central cycle. K = Q[T]/(T*(T-6)^2-24)."""
from fractions import Fraction as Q
from itertools import product,permutations
assert __debug__
def solve(M,b):
    # Possibly rectangular. Check consistency on all rows.
    n=len(M[0])
    rows=[list(r)+[v] for r,v in zip(M,b)]
    for j in range(n):
        k=next(i for i in range(j,len(rows)) if rows[i][j])
        rows[j],rows[k]=rows[k],rows[j]
        p=rows[j][j]
        rows[j]=[x/p for x in rows[j]]
        for k,r in enumerate(rows):
            if k!=j and r[j]:rows[k]=[x-r[j]*t for x,t in zip(r,rows[j])]
    assert all(not r[-1] for r in rows[n:])
    z=[r[-1] for r in rows[:n]]
    assert all(sum(x*y for x,y in zip(r,z))==v for r,v in zip(M,b))
    return z
def co(v):
    return v if isinstance(v,K) else K(v)
class K:
    def __init__(self,a,b=0,c=0):self.c=(Q(a),Q(b),Q(c))
    def __repr__(self):return str(tuple(map(str,self.c)))
    def __bool__(self):return any(self.c)
    def __eq__(self,v):return self.c==co(v).c
    def __add__(self,v):return K(*(x+y for x,y in zip(self.c,co(v).c)))
    __radd__=__add__
    def __neg__(self):return K(*(-x for x in self.c))
    def __sub__(self,v):return self+-co(v)
    def __rsub__(self,v):return -self+v
    def __mul__(self,v):
        c=[Q(0)]*5
        for i,x in enumerate(self.c):
            for j,y in enumerate(co(v).c):c[i+j]+=x*y
        for i in (4,3):
            c[i-1]+=12*c[i]
            c[i-2]-=36*c[i]
            c[i-3]+=24*c[i]
        return K(*c[:3])
    __rmul__=__mul__
    def inv(self):
        M=list(zip(*[(z*self).c for z in [1,T,T*T]]))
        return K(*solve(M,[Q(1),Q(0),Q(0)]))
    def __truediv__(self,v):return self*co(v).inv()
    def __rtruediv__(self,v):return v*self.inv()
    def bounds(self):
        a,b,c=self.c
        h=[a+b*x+c*y*y for x in (TL,TU) for y in (TL,TU)]
        return min(h),max(h)
def poly(x):return x*(x-6)*(x-6)-24
T=K(0,1)
TL=Q('7.75877048314363');TU=Q('7.75877048314364')
assert poly(TL)<0<poly(TU) and TL>6
C=(T-4)/4
V=(T-3)/6
assert 8*C*C*C-6*C==1 and V==(1+4*C)/6
def mul(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def shift(A,z):
    return [[x+z*int(i==j) for j,x in enumerate(row)] for i,row in enumerate(A)]
def columns():
    R=[[2,1,0],[1,3,1],[0,1,1]]
    B=[solve(shift(R,(T-6)/4),v) for v in shift(R,T-3)]
    assert B==list(map(list,zip(*B)))
    assert sum(t[i] for i,t in enumerate(mul(R,B)))==2*T
    assert mul(mul(B,R),B)==[[2*T*int(i==j) for j in range(3)] for i in range(3)]
    s=[(b+c) for a,b,c in B]
    p=[u*u/(2*T) for u in s]
    assert sum(p)==1
    assert (p[2]-3*p[0]*p[1]).bounds()[0]>0
    assert (p[1]*p[2]-3*p[0]).bounds()[0]>0
    a,b=B[0][:2];c,d=B[1][:2]
    # Two phase labels exp(+-i*pi/3) and one real label.
    F=(2*a*d+a*c+b*d-b*c)/(2*T)
    J=s[1]*s[2]/(2*T)
    assert min(x.bounds()[0] for x in (F,J,*p))>0
    for g,h in permutations(range(3),2):
        t=p if h==(g+1)%3 else [p[1],p[0],p[2]]
        t=t[-g:]+t[:-g]
        D=[[K(0)]*3 for i in range(3)]
        D[g]=[1-q for q in t];D[h]=t
        L=[K(0)]*3
        L[g]=F;L[h]=J
        yield [K(1),*D[0],*D[1],*L]
    yield [K(1),*[K(a)/9 for a in [4,4,1,1,4,4]],*([4*C/9]*3)]
def tangent(x):
    y=[1-x[(i+1)%3] for i in range(3)]
    D=[[K(0)]*3 for _ in range(3)]
    for i in range(3):
        D[i][i]=V*x[i];D[i][(i+1)%3]=V*y[i]
        D[i]=[a+(1-V)*(x[i]+y[i])/3 for a in D[i]]
    return [K(1),*D[0],*D[1],*[V*(a+b)/2 for a,b in zip(x,y)]]
def central():
    M=list(zip(*columns()))
    lower=Q(1)
    for x in product((Q(21,50),Q(29,50)),repeat=3):
        w=solve(M,tangent(x))
        lower=min([lower]+[z.bounds()[0] for z in w])
    z=solve(M,tangent([Q(1,2)]*3))
    assert z==[Q(1,8)]*6+[Q(1,4)]
    assert lower>0
    print('PASS cubic tangent on [0.42,0.58]^3, minimum weight floor at 1e-10',int(lower*10**10))
if __name__=="__main__":central()
