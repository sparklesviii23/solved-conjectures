from fractions import Fraction as Q
from math import factorial
n=0
for j in range(1,51):
    for k in range(j+1):
        assert Q(factorial(2*k),j**(2*k))<=4**j
        n+=1
# Exact optimal exposure identity in rational proxy coefficients.
for j in range(1,61):
    a=[Q((-1)**i,i*i+1)*Q(9,10)**(i*i) for i in range(j+1)]
    s=sum(map(abs,a))
    w=[abs(x)/s for x in a]
    assert sum(w)==1
    assert sum(x*x/p for x,p in zip(a,w))==s*s
# Nonasymptotic interpolation check: amplification bound from explicit denominators.
from math import comb
for m in range(2,31):
    xs=[Q(i,m-1) for i in range(m)]
    for R in [1,2,5,11]:
        for y in [Q(-R),Q(0),Q(R)]:
            v=[]
            for i,x in enumerate(xs):
                p=Q(1)
                for k,z in enumerate(xs):
                    if i!=k:p*=(y-z)/(x-z)
                v.append(p)
            B=Q(2**(m-1)*(R+1)**(m-1)*(m-1)**(m-1),factorial(m-1))
            assert sum(map(abs,v))<=B
print(f'PASS {n} exact factorial comparisons, 60 allocation identities and 348 cardinal bounds')
