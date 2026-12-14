"""Independent grid check of moment identities and subdivision evaluations."""
from fractions import Fraction as Q
from itertools import product
from math import comb
from pathlib import Path
import runpy
if not __debug__:raise RuntimeError('Assertions required')
m=runpy.run_path(str(Path(__file__).with_name('triples.py')))
P,net,split=m['P'],m['net'],m['split']
for a,b in product([Q(i,12) for i in range(5)],repeat=2):
    l=a,b,1-a-b
    h=b-l[2],l[2]-a,a-b
    e=a*b+(a+b)*l[2]; D=a*b*l[2]
    for i,expected in enumerate([1-4*e-4*D+6*e**2,6*D-2*e**2,6*(1-3*e)**2]):
        u,v=[(l,l),(l,h),(h,h)][i]
        assert sum((2-int(j==k))*u[j]*u[k]*v[j]*v[k] for j,k in product(range(3),repeat=2))==expected
print("PASS moment identities degree-four grid")
def value(t,point):
    shape,A=t
    def basis(n,r,x):
        return comb(n-1,r)*x**r*(1-x)**(n-1-r)
    weights=[[basis(n,r,x) for r in range(n)] for n,x in zip(shape,point)]
    return sum(c*a*b*d for c,(a,b,d) in zip(A,product(*weights),strict=True))
p=P({(0,0,0):Q(1),(1,3,2):Q(-7,4),(2,0,4):Q(5,3),(4,1,1):Q(17,11)})
T=net(p)
for path in product([0,1],repeat=5):
    t=T; L=[Q(0)]*3; w=[Q(1)]*3
    for i,r in enumerate(path):
        t=split(t)[r]
        w[i%3]/=2;L[i%3]+=r*w[i%3]
    for j in range(1,4):
        x=[Q(j,7),Q(1,3),Q(2,5)]
        pt=[l+y*z for l,y,z in zip(L,w,x)]
        y=sum(c*pt[0]**i*pt[1]**k*pt[2]**r for (i,k,r),c in p.items())
        assert value(t,x[2:]+x[:2])==y*value(T,[0,0,0])*2**sum(T[0][i%3]-1 for i in range(5))
print('PASS asymmetric net and split checks')
