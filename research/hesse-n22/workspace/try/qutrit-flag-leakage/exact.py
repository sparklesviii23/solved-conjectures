"""Integer-complex replay of ten rounded, exactly whitened examples."""
from itertools import permutations,combinations
from fractions import Fraction as Q
import json
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
def mul(z,w):
    a,b=z;c,d=w
    return (a*c-b*d,a*d+b*c)
def conj(z):return z[0],-z[1]
def add(x):
    y=list(x)
    return sum(a for a,b in y),sum(b for a,b in y)
def norm(z):return z[0]**2+z[1]**2
def dot(x,y):return add(mul(conj(a),b) for a,b in zip(x,y))
def triple(x,y,z):
    return add(mul(mul(x[i],y[j]),(s*z[k][0],s*z[k][1])) for i,j,k in permutations(range(3)) for s in [1 if (j-i)%3==1 else -1])
def check(o):
    z=o['z'];f=o['f'];n=len(z);A=range(n)
    # det(sum zz*) and z_i* adj(sum zz*) z_j by Cauchy-Binet
    Z=sum(norm(triple(*x)) for x in combinations(z,3))
    assert Z>0
    d=[[triple(v,y,w) for y,w in combinations(z,2)] for v in z]
    w=[Q(dot(a,a)[0],Z) for a in d]
    assert sum(w)==3 and min(w)>0
    F=sum(norm(dot(a,f)) for a in z)
    x=[Q(norm(dot(a,f)),F)/b for a,b in zip(z,w)]
    assert min(x)>=0 and max(x)<=1 and sum(a*b for a,b in zip(x,w))==1
    e=sum(b*a*(1-a) for a,b in zip(x,w))/3
    L=[[Q(norm(dot(d[i],d[j])),Z*Z)/(w[i]*w[j]) for i in A] for j in A]
    s=min(L[i][j]+L[i][k]+L[j][k]for i,j,k in combinations(A,3))
    assert s<Q('.202')
    print(o['id'],'leakage upper in 1e-10',-((-e*10**10)//1),'overlap sum upper in 1e-5',-((-s*10**5)//1))
    return e
rows=json.loads(Path(__file__).with_name('frames.json').read_text())
leaks=list(map(check,rows))
assert len(leaks)==10
assert sum(e<Q('.00000196') for e in leaks)==4
assert sum(e<Q('.00013169') for e in leaks)==9
print('4 direct simulations by leakage, 9 contacts by leakage and 10 contacts by triples PASS')
