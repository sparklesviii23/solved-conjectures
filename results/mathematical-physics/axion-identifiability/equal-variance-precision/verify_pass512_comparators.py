"""Exact midpoint, gap and importance-weight identities."""
from fractions import Fraction as F
n=0
for K in range(1,70):
    dx=F(2,K)
    u=[-1+(i+F(1,2))*dx for i in range(K)]
    for j in range(81):
        d=-1+F(j,40)
        assert abs(1-d-dx*sum(x>=d for x in u))<=dx
        n+=1
# Exact finite quadrature version of the importance-weight identity and envelope.
for K in range(2,31):
    lam=[F(i+1,2*K) for i in range(K)]
    I=sum(1/x for x in lam)
    ps=[1/(x*I) for x in lam]
    assert sum(ps)==1 and sum(1/(p*x*x) for p,x in zip(ps,lam))==I*I
    for j in range(K):
        alpha=F(1,5)
        for B in (0,1):
            mean=alpha+lam[j]*B
            W0=-alpha/(ps[j]*lam[j])
            W1=(1-alpha)/(ps[j]*lam[j])
            assert ps[j]*((1-mean)*W0+mean*W1)==B
            assert max(abs(W0),abs(W1))<=I
            n+=1
print(f"{n} exact midpoint and reference-weight checks")
