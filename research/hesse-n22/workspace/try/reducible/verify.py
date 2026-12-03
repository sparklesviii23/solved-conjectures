"""Exact replay. Place beside edges.gz or run the self-contained zip application."""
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
path=Path(sys.argv[0])
if zipfile.is_zipfile(path):
    with zipfile.ZipFile(path) as z:
        data=z.read('edges.gz')
else:
    data=Path(__file__).with_name('edges.gz').read_bytes()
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
print('PASS: all 45045 angular nodes, exact marginal repairs, PSD cones and continuum attenuation')
# Strict Hesse comparison using its exact cubic, increasing for t >= 3/4.
vtest=F(793129,10**6)
def cubic(t):
    return 72*t**3-36*t*t-18*t+1
assert cubic(F(3,4))<0<cubic(vtest) and vtest<v
eta=F(1,250000**2)
delta=F(3,10**17)
beta=delta/eta
slab_center=F(793253,10**6)
lam=vtest/slab_center
rel=F(1,250000)+3*beta
assert beta<1-lam and (1+beta)**2*(1-beta)>=1
assert lam*(6*slab_center-1)*rel+5*beta/(3-beta)<(1-lam)/3
print('PASS: strict operator-norm slab, epsilon = 3 x 10^-17, visibility = 793129/1000000')

# Alternating series with signed rational remainders.
def atan_bounds(r):
    x=F(1,r)
    a=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(30))
    return a,a+x**61/61
al,ah=atan_bounds(5)
bl,bh=atan_bounds(239)
pil,pih=16*al-4*bh,16*ah-4*bl
assert 3<pil<pih<4
def cosine_bounds(n):
    def partial(x):
        return sum((-1)**k*x**(2*k)/math.factorial(2*k) for k in range(12))
    a=partial(pih/n)
    b=partial(pil/n)+(pil/n)**24/math.factorial(24)
    return I(a*S//1,-(-b*S//1))
ct=cosine_bounds(26)
cp=cosine_bounds(16)
theta,phi=angles(ct,52),angles(cp,16)
v4=F(782331,10**6)
q=(1-v4)/2
signal=integer(7848)/integer(10000)
assert (signal*half(ct)*half(half(cp))).lo*v4.denominator>S*v4.numerator
sharpen(v4,F(782441,10**6))
def source(name):
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            return z.read(name)
    return Path(__file__).with_name(name).read_bytes()
plan=iter(json.loads(source('double_planar.json')))
num,den=q.numerator,q.denominator
for a in range(1,26):
    for b in range(a,26):
        d=52-a-b
        if not b<=d<26:
            continue
        key,data=next(plan)
        assert key==[a,b,d] and len(data)==12 and all(type(k) is int for k in data)
        # Opposite arc sines give the positive barycentric coordinates of zero.
        h=[theta[k][1] for k in (b,d,a)]
        c=[two*y/(h[0]+h[1]+h[2]) for y in h]
        rows=[[0,0] for _ in c]
        for e,(i,j) in enumerate(itertools.combinations(range(3),2)):
            w=(one+-c[3-i-j]).lo*D//S
            ui=data[4*e:4*e+2];uj=data[4*e+2:4*e+4]
            for k,vec in ((i,ui),(j,uj)):
                cone(vec,(den-num)*w-20*den,den)
                for t in range(2):
                    rows[k][t]+=vec[t]
            cone([x+y for x,y in zip(ui,uj)],2*num*w-40*den,den)
        for r,cc,angle in zip(rows,c,(0,a,a+b)):
            for k,x in zip(r,theta[angle]):
                close(signal*cc*x,k)
assert next(plan,None) is None
import io
pairs=[(i,j) for i in range(1,26) for j in range(i,26-i)]
count=0
repairs={tuple(k):v for k,v in json.loads(source('double_repair.json'))}
assert len(repairs)==3
with gzip.GzipFile(fileobj=io.BytesIO(source('double_edges.gz'))) as records:
    for P,Q in itertools.combinations_with_replacement(pairs,2):
        c=targets(P,Q)
        for m in range(1,16):
            node=(*P,*Q,m)
            if node in repairs:
                check(node,c,repairs.pop(node),q,True)
            else:
                key,values=json.loads(next(records))
                assert tuple(key)==node
                check(key,c,values,q)
            count+=1
    assert next(records,None) is None
assert count==183690 and not repairs
print('PASS: double flag, 56 planar triples and',count,'nonplanar nodes')
def flagged_poly(x):
    coeff=[1326634929,-1571541750,13239855,342101772,-456705,-14959926,-384191]
    y=0
    for a in coeff:
        y=y*x+a
    return y
fl,fh=F(78233002283305,10**14),F(78233002283306,10**14)
assert flagged_poly(fl)*flagged_poly(fh)<0 and fh<v4
assert signal.hi*q.denominator<=(q.denominator-q.numerator)*S
print('PASS: both strict benchmark comparisons')
