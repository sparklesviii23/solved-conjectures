from math import comb,factorial
from fractions import Fraction as Q
cases=0
for m in range(2,31):
    xs=[Q(1,2)+Q(i,2*m) for i in range(m+1)]
    weights=[Q((-1)**i*comb(m,i),2**(m-1)) for i in range(m+1)]
    assert sum(w for w in weights if w>0)==1
    assert sum(w for w in weights if w<0)==-1
    assert all(sum(w*x**j for x,w in zip(xs,weights))==0 for j in range(m))
    assert sum(abs(sum(weights[:i+1])) for i in range(m))*Q(1,2*m)==Q(1,2*m)
    cases+=1
# Exact polynomial interpolation cardinal identities at rational complex-disk
# proxies represented here by displaced real rational points.
for m in range(2,17):
    nodes=[Q(1)+Q(i,m-1) for i in range(m)]
    for x in [Q(-5,2),Q(0),Q(3,2),Q(13,3)]:
        def card(i):
            z=Q(1)
            for j,u in enumerate(nodes):
                if i!=j: z *= (x-u)/(nodes[i]-u)
            return z
        cs=list(map(card,range(m)))
        for j in range(m):
            assert sum(c*u**j for c,u in zip(cs,nodes))==x**j
print(f'PASS: {cases} exact binomial moment/W1 witnesses and 540 rational interpolation identities')
