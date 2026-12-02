from fractions import Fraction as Q
from itertools import product
n=0
for k in range(1,31):
    t=Q(1,k+3)
    c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
    assert c*c+s*s==1
    for A in [Q(0),Q(1,5),Q(5,3)]:
        for sigma in [Q(1,4),Q(3,2)]:
            v=[]
            for e,f,g,h in product([-1,1],repeat=4):
                x,y=A*c+sigma*e,A*s+sigma*f
                z,w=A*c+sigma*g,A*s+sigma*h
                v.append(x*z+y*w)
            assert sum(v)/16==A*A
            assert sum((u-A*A)**2 for u in v)/16==2*A*A*sigma*sigma+2*sigma**4
            n+=1
# Exact shifted-grid disjointness up to period l by integer residues.
for L in range(1,51):
    l=Q(1,17);eps=l/(4*(L+1))
    u=[j*l/(L+1) for j in range(L+1)]
    for i,x in enumerate(u):
        for y in u[i+1:]:
            assert min(y-x,l-(y-x))>2*eps
            n+=1
print(f'PASS {n} exact cross-product and shifted-guard checks')
