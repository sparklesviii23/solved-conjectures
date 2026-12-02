from fractions import Fraction as Q
from math import comb
# Check exact mass-squared phase aggregation on discrete cells via rational unit phases.
def phase(z):
    return ((1-z*z)/(1+z*z), 2*z/(1+z*z))
n=0
for h_inv in [4,8,12,16,24,32,48]:
    for k in range(1,21):
        mass=[Q(k,3*k+4),Q(k+1,3*k+4),Q(k+3,3*k+4)]
        assert sum(mass)==1
        ph=[phase(Q(i,h_inv)) for i in [-1,0,1]]
        re=sum(m*p[0] for m,p in zip(mass,ph))
        im=sum(m*p[1] for m,p in zip(mass,ph))
        u=re*re+im*im
        assert 1-Q(4,h_inv*h_inv)<=u<=1
        n+=1
# Exact majority tail bound with group failure probability 1/8.
for R in [3,5,7,9,13,17,21,31]:
    p=Q(1,8)
    tail=sum(comb(R,k)*p**k*(1-p)**(R-k) for k in range((R+1)//2,R+1))
    assert tail<=Q(3,4)**R
    n+=1
print(f'PASS {n} exact cell phase attenuation and median concentration bounds')
