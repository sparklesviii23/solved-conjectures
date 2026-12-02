from fractions import Fraction as Q
from itertools import product
from math import floor,ceil
n=0
for m in range(1,151):
    for s in [Q(1,100),Q(1,12),Q(1,5),Q(3,10)]:
        near=[Q(2*j,m)-1 for j in range(ceil(m*(1-s)/2),floor(m*(1+s)/2)+1)]
        assert bool(near)==(m%2==0 or s>=Q(1,m))
        assert set(near)=={-x for x in near}
        if near:
            U=set(near)|{-1,1}
            assert all((m*(x+y)).denominator==1 and int(m*(x+y))%2==0 for x,y in product(U,repeat=2))
        n+=1
# Exact interval bound for the diffuse separation on a phase scale pi.
count=0
for m in range(1,60):
    for phase in [Q(-1,3),Q(0),Q(1,5),Q(1)]:
        for h in [Q(1,200),Q(1,100),Q(1,30)]:
            s=Q(3,10)
            overlap=Q(0)
            for k in range(-m-5,m+6):
                a=max(-s,(phase+2*k-h)/m)
                b=min(s,(phase+2*k+h)/m)
                overlap+=max(Q(0),b-a)
            assert overlap<=2*h*(s+2)
            count+=1
print(f'PASS {n} exact wrap cases and {count} rational diffuse-gap bounds')
