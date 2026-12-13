"""Exact proof of failure when a ternary assignment must include a largest weight."""
from fractions import Fraction as Q
from pathlib import Path
import json
assert __debug__
a,u=Q(613,1000),Q(4612,10**4)
v=(3-a-2*u)/3
x,y=(1-a)/(2*u),1-1/(3*v)
assert 0<u<a<1 and 0<v<a and 0<x<1 and 0<y<1
assert (a+2*u*x,2*u*(1-x)+3*v*y,3*v*(1-y))==(1,1,1)
print('weights',a,u,v,'squared components',x,y)
lo,al=Q(6895719,10**8),Q(6895720,10**8)
def p(z):
    T=3+6*(1-3*z)
    assert T>6
    return T*(T-6)**2-24
assert p(lo)>0>p(al)
eps=Q(1,100000)
m,n,t,w,c,b=[Q(z,10**6) for z in [354189,416112,243251,859552,16223,991808]]
assert min(m,n,t,w,c,b)>0
D=(x/(1-x),Q(1),(1-y)/y)
# Hermitian matrices in the congruence coordinates. Off-diagonals 01 and
# 02 are real, and the 12 entry is real + i*sqrt(3)*imag.
def scaled(d,h,xy=0,bc=0,imag=0):
    return tuple((d[i]-al*h)*D[i] for i in range(3))+(xy,0,bc,imag)
def shift(A,s):return tuple(A[i]+s*D[i] for i in range(3))+A[3:]
def sub(A,B):return tuple(x-y for x,y in zip(A,B))
def minors(A):
    a,d,f,r,s,u,v=A
    return a,a*d-r*r,a*d*f-a*(u*u+3*v*v)-d*s*s-f*r*r+2*r*s*u
def check(A):
    vals=minors(A)
    assert min(vals)>0
    return min(vals)
C=[scaled((0,m,n),m+n)]
C.extend(scaled((t*(1-x),t*x,w),t+w,-i*t*x) for i in (1,-1))
for q,r in [(1,0),(Q(1,2),Q(1,2)),(Q(1,2),-Q(1,2))]:
    C.append(scaled((c,b*(1-y),b*y),b+c,bc=-q*b*(1-y),imag=r*b*(1-y)))
s=[m+n,t+w,t+w,c+b,c+b,c+b]
price=[z*(1-3*al) for z in s]
assert min(price)>eps
for i,j in [(0,1),(0,3),(1,2),(1,3),(4,5)]:
    for k,l in [(i,j),(j,i)]:
        check(shift(sub(C[k],C[l]),price[l]-eps))
print('PASS constant and binary assignments, both orientations.')
def triples(path):
    data=json.loads(Path(path).read_text())
    assert len(data)==3
    for (Y,L),J in zip(data,[(0,1,2),(0,1,3),(0,4,5)]):
        assert len(Y)==len(L)==3 and all(len(r)==3 for r in Y)
        assert Y==[list(r) for r in zip(*Y)]
        assert all(type(k)==int for r in Y+[L] for k in r)
        g=Q(1,10**8)
        R=tuple(g*Y[i][j] for i,j in [(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)])+(0,)
        val=sum(g*Y[i][i]/D[i] for i in range(3))+g*sum(L)
        assert val>eps
        for i,k in zip(J,L):
            check(shift(sub(C[i],R),-g*k))
        print('triple',J,'lower bound in 1e-10 units',val*10**10//1)
if __name__=="__main__":
    triples(Path(__file__).with_name('proof.json'))
    # Fourier basis, with the three trine labels and no other labels.
    cut=(1-3*lo)*(c+b)+Q(3,25)
    assert 4*b*b*y*(1-y)>cut*cut
    print('PASS all assignments with the largest label lose by more than 1/100000.')
    print('PASS Fourier assignment without the largest label wins by more than 3/25.')
