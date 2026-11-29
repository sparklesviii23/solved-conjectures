"""Exact replay of the click mixture construction and witness inequalities."""
from fractions import Fraction as Q
from itertools import product
basis=list(product(range(2),repeat=2))
checks=0
for n,e1,e2 in product([Q(1,10),Q(1),Q(10)], [Q(1,100),Q(1,2),Q(3,4)], [Q(1,100),Q(1,3),Q(7,8)]):
    g=lambda a: 1/(1+n*(1-a))
    p00=g((1-e1)*(1-e2))
    t=[p00,g(1-e1)-p00,g(1-e2)-p00,1-g(1-e1)-g(1-e2)+p00]
    assert min(t)>0 and sum(t)==1
    δ=min(t)/32
    inv=[[1-δ,-δ],[-δ,1-δ]]
    w=[sum(inv[a][c]*inv[b][d]*t[j] for j,(c,d) in enumerate(basis))/(1-2*δ)**2 for a,b in basis]
    assert min(w)>0 and sum(w)==1
    M=[[1-δ,δ],[δ,1-δ]]
    assert [sum(M[a][c]*M[b][d]*w[j] for j,(c,d) in enumerate(basis)) for a,b in basis]==t
    assert (e1*n)**2*(e2*n)**2-(e1*e2*n*(n+1))**2<0
    checks+=4
print(f"{checks} exact checks passed.")
