from math import comb
from fractions import Fraction as Q
# Real centered normalized Poisson moments as polynomials in inverse exposure.
def moments(R):
    moms=[{0:Q(1)},{ }]
    for r in range(2,R+1):
        m={}
        for j in range(2,r+1):
            for d,c in moms[r-j].items():
                e=d+j-1
                m[e]=m.get(e,0)+comb(r-1,j-1)*Q(7,3)*c
        moms.append(m)
    return moms
M=moments(24)
n=0
for q in range(1,13):
    weights=[(-1)**(j-1)*comb(q,j) for j in range(1,q+1)]
    assert sum(weights)==1
    for d in range(1,q):
        assert sum(a*j**d for j,a in enumerate(weights,1))==0
        n+=1
    for r in range(2,2*q+1):
        assert all((r+1)//2<=d<=r-1 for d in M[r])
        for d,c in M[r].items():
            if d<q:
                assert sum(a*c*j**d for j,a in enumerate(weights,1))==0
                n+=1
print(f'PASS {n} exact Richardson cancellations and Poisson moment degree checks through order 24')
