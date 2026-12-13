from fractions import Fraction as F
from itertools import product
r=range(3)
def mat(f):return [[f(i,j) for j in r] for i in r]
I=mat(lambda i,j:F(i==j))
def tr(X):return sum(X[i][i] for i in r)
def add(*Xs):return mat(lambda i,j:sum(X[i][j] for X in Xs))
def scale(c,X):return mat(lambda i,j:c*X[i][j])
def sub(X,Y):return add(X,scale(-1,Y))
def mul(X,Y):return mat(lambda i,j:sum(X[i][k]*Y[k][j] for k in r))
def dot(X,Y):return tr(mul(X,Y))
def sq(X):return mul(X,X)
def minors(X):
    a,b,c=X[0]
    d,e,f=X[1]
    g,h,k=X[2]
    return a,a*e-b*d,a*(e*k-f*h)-b*(d*k-f*g)+c*(d*h-e*g)
def ray(w):return mat(lambda i,j:F(w[i]*w[j],sum(x*x for x in w)))
P=[ray([[0,k,1][i-j] for i in r]) for k in (1,-1) for j in r]
assert add(*P)==scale(2,I)
N=range(6)
def trial(v,t):
    a=(1-v)/3
    A=[scale(F(1,2),sub(I,X)) for X in P]
    if t:
        A[0]=scale(F(11,50),add(P[3],scale(9,ray([1,0,0]))))
    s=list(map(tr,A))
    C=[sub(B,scale(a*q,I)) for q,B in zip(s,A)]
    S=[add(scale(v,X),scale(a,I)) for X in P]
    assert all(mul(X,B)==scale(0,I) for X,B in zip(P,A))
    L=scale(F(1,2),add(*(mul(B,Y) for B,Y in zip(C,S))))
    assert tr(L)==0
    M=sub(scale(F(1,2),add(*(mul(mul(B,Y),B) for B,Y in zip(C,S)))),sq(L))
    gap=2*dot(M,M)-tr(M)**2
    checks=[]
    for j in N:
        avg=F(0)
        for i in N:
            D=sub(C[j],C[i])
            checks.extend(minors(add(D,scale(v*s[i],I))))
            H=dot(sq(D),S[i])
            X=dot(A[j],P[i])
            if i!=j:checks.append(v*v*(s[j]+2*max(s))*X-H)
            avg+=(H+v*v*s[i]*X)/6
        checks.append(v*v*(s[j]**2/3+s[j]*sum(s)/6)-avg)
    return [gap,*checks]

# Values at nine interpolation nodes determine each polynomial of degree <= 8.
# Convert by exact Gaussian elimination to Bernstein coefficients.
from math import comb
d=8
def coefficients(rows):
    B=[]
    for i,values in enumerate(rows):
        x=F(i,d)
        B.append([comb(d,j)*x**j*(1-x)**(d-j) for j in range(d+1)]+values)
    for i in range(d+1):
        p=B[i][i]
        B[i]=[x/p for x in B[i]]
        for j in range(d+1):
            if i!=j:
                q=B[j][i]
                B[j]=[x-q*y for x,y in zip(B[j],B[i])]
    return [row[d+1:] for row in B]
for t in (0,1):
    rows=coefficients([trial(F('.763')+F(i,d)*F('.03013'),t) for i in range(d+1)])
    sign=1 if t else -1
    margin=min(sign*row[0] for row in rows)
    other=min(min(row[1:]) for row in rows)
    assert margin>0 and other>0
    print('biased' if t else 'uniform','gap sign',sign,'absolute lower bound',margin,
          'binary and pair lower bound',other)

# Negative coordinate in the zero slot, positive in other slots.
U=[ray([(-1 if i==j else 2) for i in r]) for j in r]
assert add(*U)==I
assert all(dot(U[j],P[j])==F(8,9) for j in r)
assert F(1,18)<(1-F('.79313'))/3
print('uniform winning column cost',F(1,18))
