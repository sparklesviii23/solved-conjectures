"""Exact polynomial control-variate weights and lower exponent bookkeeping."""
from fractions import Fraction as F
n=0
def poly_mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def evalp(p,x):return sum(c*x**j for j,c in enumerate(p))
for r in range(9):
    u=[F(j+1,r+2) for j in range(r+1)]
    spp=[]
    for j in range(r+1):
        p=[F(1)]
        for i in range(r+1):
            if i!=j:p=poly_mul(p,[-u[i]/(u[j]-u[i]),1/(u[j]-u[i])])
        spp.append(p)
    for d in range(r+1):
        exact=sum(u[j]**d*sum(c/F(i+1) for i,c in enumerate(p)) for j,p in enumerate(spp))
        assert exact==F(1,d+1)
        for t in range(15):
            x=F(t,14)
            assert sum(u[j]**d*evalp(p,x) for j,p in enumerate(spp))==x**d
            n+=1
# Compare exponents with rational half-powers by using integer doubled exponents.
for K in range(1,85):
    for twice_s in range(2,20):
        assert 2*twice_s>=twice_s+2
        assert F(2*K+2-K,(K+1)**(twice_s+2))>=F(1,(K+1)**(twice_s+1))
        n+=1
print(f"{n} exact polynomial-reproduction and exponent checks")
