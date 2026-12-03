"""Qutrit-only replay adapted from try/reducible/verify.py.

All angular node arithmetic and integer cone checks are inherited verbatim.
The broader historical comparison and higher-dimensional checks are omitted.
"""

import gzip
import itertools
import json
import math
import sys
import zipfile
from pathlib import Path
from fractions import Fraction as F

# Closed intervals on a fixed integer lattice. All divisions round outwards.
S = 10**32
D = 10**9
class I:
    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi
    def __add__(a,b):
        return I(a.lo+b.lo,a.hi+b.hi)
    def __neg__(a):
        return I(-a.hi,-a.lo)
    def __mul__(a,b):
        p = [x*y for x in (a.lo,a.hi) for y in (b.lo,b.hi)]
        return I(min(p)//S,-(-max(p)//S))
    def __truediv__(a,b):
        assert b.lo>0
        p = [(x*S,y) for x in (a.lo,a.hi) for y in (b.lo,b.hi)]
        return I(min(x//y for x,y in p),max(-(-x//y) for x,y in p))
    def sqrt(a):
        assert a.lo>=0
        return I(math.isqrt(a.lo*S),math.isqrt(a.hi*S)+1)

def integer(x):
    return I(x*S,x*S)
zero,one,two = map(integer,range(3))
def half(c):
    return ((one+c)/two).sqrt()
def angles(c,n):
    s = (one + -(c*c)).sqrt()
    # The preceding expression is 1-c^2.
    x,y=one,zero
    out=[]
    for _ in range(n):
        out.append((x,y))
        x,y=x*c+-y*s,x*s+y*c
    return out

def targets(P,Q):
    u,v=P
    x,y=Q
    h=[theta[i][1] for i in (*P,*Q)]
    A=theta[u+v][1]/(h[0]+h[1])
    B=theta[x+y][1]/(h[2]+h[3])
    c=[two*B/(A+B)*h[1-i]/(h[0]+h[1]) for i in range(2)]
    c += [two*A/(A+B)*h[5-i]/(h[2]+h[3]) for i in (2,3)]
    return c

def close(x,k):
    assert (k-20)*S<=D*x.lo<=D*x.hi<=(k+20)*S

def cone(vec,numerator,den):
    assert numerator>0 and sum(x*x for x in vec)*den**2 < numerator**2

def check(key,c,data,q,flex=False):
    den=q.denominator
    num=q.numerator
    u,v,x,y,m=key
    C,T=phi[m]
    dirs=[(theta[u][1],zero,theta[u][0]),(-theta[v][1],zero,theta[v][0]),
          (theta[x][1]*C,theta[x][1]*T,-theta[x][0]),
          (-theta[y][1]*C,-theta[y][1]*T,-theta[y][0])]
    rows=[[0]*4 for _ in range(4)]
    stride=9 if flex else 7
    offsets=[0]*4
    assert len(data)==6*stride and all(type(a) is int for a in data)
    for e,(i,j) in enumerate(itertools.combinations(range(4),2)):
        w,*coords=data[e*stride:e*stride+7]
        s,t=data[e*stride+7:e*stride+9] if flex else (0,0)
        offsets[i]+=s
        offsets[j]+=t
        # Exact correction to each offset is at most 20/D.
        leakage_error=20 if flex else 0
        for p,h,err in ((num,-s,leakage_error),(num,-t,leakage_error),(den-2*num,s+t,2*leakage_error)):
            assert p*(w-40)+den*(h-err)>0
        for k,label in enumerate((i,j)):
            vec=coords[3*k:3*k+3]
            cone(vec,(den-num)*(w-40)+den*((s,t)[k]-leakage_error-20),den)
            for component,a in enumerate([w,*vec]):
                rows[label][component]+=a
        cone([coords[t]+coords[t+3] for t in range(3)],2*num*(w-40)-den*(s+t+2*leakage_error+40),den)
    assert max(map(abs,offsets))<=20
    for i,row in enumerate(rows):
        close(c[i],row[0])
        for x,k in zip(dirs[i],row[1:]):
            close(signal*c[i]*x,k)

ct=half(half((one+integer(5).sqrt())/integer(4)))
cp=half(integer(3).sqrt()/two)
theta,phi=angles(ct,20),angles(cp,12)
signal=integer(7974)/integer(10000)
v=F(79313,100000)
q=(1-v)/3
assert (signal*half(ct)*half(half(cp))).lo*v.denominator>S*v.numerator
assert (F(7974,10000)/(1-q))**2 < F(3,4)
def sharpen(base,improved):
    # Mix the mesh simulator with the zero-leakage qubit measurement.
    mass=(1-improved)/(1-base)
    plane_floor=F(81649,100000)
    assert plane_floor**2<F(2,3) and 0<mass<1
    assert mass*F((signal*half(ct)*half(half(cp))).lo,S)+(1-mass)*plane_floor>improved
sharpen(v,F(793253,10**6))


def replay():
    path=Path(sys.argv[0])
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            data=z.read('qutrit_edges.gz')
    else:
        data=Path(__file__).with_name('qutrit_edges.gz').read_bytes()
    records=iter(json.loads(gzip.decompress(data)))
    pairs=[(i,j) for i in range(1,20) for j in range(i,20-i)]
    count=0
    for P,Q in itertools.combinations_with_replacement(pairs,2):
        c=targets(P,Q)
        for m in range(1,12):
            key,values=next(records)
            assert tuple(key)==(*P,*Q,m)
            check(key,c,values,q)
            count+=1
    assert next(records,None) is None and count==45045
    print('Exact qutrit reducing-line floor 793253/1000000 verified on 45045 angular nodes.')


if __name__ == "__main__":
    replay()
