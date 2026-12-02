from fractions import Fraction as Q
from math import comb
n=0
for j in range(1,21):
    nodes=[Q(i,16*j) for i in range(j+1)]
    for y in [Q(0),Q(1,4),Q(1,3),Q(1),Q(4)]:
        w=[]
        for i,x in enumerate(nodes):
            v=Q(1)
            for k,z in enumerate(nodes):
                if i!=k:v*=(y-z)/(x-z)
            w.append(v)
        for k in range(j+1):
            assert sum(v*x**k for v,x in zip(w,nodes))==y**k
            n+=1
    # Degree-j binomial-tail polynomial and coefficient-sum estimate.
    threshold=(j+1)//2
    coeff=[0]*(j+1)
    for i in range(threshold,j+1):
        for h in range(j-i+1):
            coeff[i+h]+=(-1)**h*comb(j,i)*comb(j-i,h)
    assert sum(map(abs,coeff))<=3**j
    for u in [Q(0),Q(1,3),Q(1,2),Q(2,3),Q(1)]:
        assert sum(c*u**k for k,c in enumerate(coeff))==sum(comb(j,i)*u**i*(1-u)**(j-i) for i in range(threshold,j+1))
print(f'PASS {n} exact nuisance moments and 100 binomial cutoff value checks')
