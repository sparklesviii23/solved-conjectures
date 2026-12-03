"""Finite exact quadrature and polynomial alias structure checks."""
from fractions import Fraction as F
n=0
# Two-node Gaussian rule on [-1,1] has roots ±1/sqrt(3), with weight one.
for k in range(4):
    q=0 if k%2 else 2*F(1,3)**(k//2)
    assert q==(0 if k%2 else F(2,k+1))
    n+=1
# Exact evaluation of query-vanishing odd polynomials, including reflections.
for k in range(1,44):
    us=[F(2*i+1-k,k+1) for i in range(k)]
    def g(x):
        y=x*(1-x*x)
        for u in us:y*=((x*x-u*u)/5)**2
        return y
    assert g(F(1))==g(F(-1))==0
    for u in us:
        assert g(u)==g(-u)==0
        n+=1
    for j in range(1,13):
        x=F(j,13)
        assert g(x)>=0 and g(-x)==-g(x)
        n+=1
# Exact identity behind the sign-definite score determinant.
x=[F(1,4),F(1,2),F(3,4)]
for a in range(1,15):
    mu=[F(a,37),F(2,7),F(3,11)]
    c=[1-u*u/2 for u in x]
    det=sum(mu)*sum(w*u*u*v for w,u,v in zip(mu,x,c))-sum(w*u*u for w,u in zip(mu,x))*sum(w*v for w,v in zip(mu,c))
    rhs=sum(mu[i]*mu[j]*(x[i]**2-x[j]**2)*(c[i]-c[j]) for i in range(3) for j in range(3))/2
    assert det==rhs<0
    n+=1
print(f"{n} exact quadrature, query-zero, and score-determinant checks")
