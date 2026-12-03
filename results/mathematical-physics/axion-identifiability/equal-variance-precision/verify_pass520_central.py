"""Exact recurrence, Fourier lattice, and extrapolation algebra."""
from fractions import Fraction as F
n=0
# V_0=1, V_1=2x-1, and V_{n+1}=2xV_n−V_{n−1}.
a,b=[1],[-1,2]
for j in range(1,70):
    assert len(b)==j+1 and sum(b)==1
    c=[0]+[2*x for x in b]
    for i,x in enumerate(a):c[i]-=x
    a,b=b,c
    n+=1
# Coefficients of normalized squared-ratio peak, and its powers have positive sum 1.
for m in range(1,31):
    p=[F(m-abs(j),m*m) for j in range(1-m,m)]
    assert sum(p)==1 and min(p)>0
    q=[F(0)]*(2*len(p)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(p):q[i+j]+=x*y
    assert sum(q)==1 and min(q)>0
    n+=1
# Extrapolation moment bases are distinct, giving a nonzero Vandermonde.
for r in range(1,16):
    x=[F(1)]+[F(1,2)**(2*j+1) for j in range(r)]
    p=F(1)
    for j in range(len(x)):
        for i in range(j):p*=x[j]-x[i]
    assert p
    n+=1
print(f"{n} exact recurrence, peak-weight, and moment-matrix checks")
