"""Exact reconstruction, contraction, Bernstein and corruption tests."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import cert,tables
from cert import ROOT,F
from math import comb
from itertools import permutations
import json,gzip

assert __debug__
def dot(a,b):return sum(u*v for u,v in zip(a,b))
def vec(a,b):return [dot(r,b) for r in a]
def mm(a,b):return [[dot(r,c) for c in zip(*b)] for r in a]
def lin(*pairs):return [[sum(s*a[i][j] for s,a in pairs) for j in range(3)] for i in range(3)]
def ray(x):return [[u*v/dot(x,x) for u in x] for v in x]
def tr(a):return sum(a[i][i] for i in range(3))
def pol(c,x):return sum(v*x**i for i,v in enumerate(c))
I=[[F(i==j) for j in range(3)] for i in range(3)]
P=[];p=[];A=[]
for g,z in enumerate([(1,2,-1),(3,-1,1),(2,3,7)]):
    H=lin((1,I),(-2,ray(list(map(F,z)))))
    assert mm(H,H)==I
    for i in range(3):
        P.append(ray(H[i]));p.append(F([2,3,7][g],36))
        A.append(lin((i+1,ray(H[(i+1)%3])),(g+1,ray(H[(i+2)%3]))))
assert lin(*zip(p,P))==lin((F(1,3),I))
v,t=cert.load(ROOT/'p725.gz')
assert v==F(29,40)
for eng in (tables,):
    f=eng.profiles(t)
    for i,j in permutations(range(9),2):
        X,Y,Z=P[i],P[j],A[i]
        assert mm(X,Z)==lin((0,I))
        s=tr(Z);x=tr(mm(X,Y));y=tr(mm(Y,Z))/s
        r=2*x-1;S=F(0)
        for k in range(9):
            if k in (i,j):continue
            L=lin((7,P[k]),(-3,I),(1,X),(1,Y))
            h=[tr(mm(B,L)) for B in (X,Y,mm(X,Y))]
            h=h+[u*y for u in h]+[tr(mm(Z,B))/s for B in (L,lin((1,mm(Y,L)),(1,mm(L,Y))),lin((1,mm(mm(Y,X),L)),(1,mm(mm(L,X),Y))))]
            u=h+[r*a for a in h]+[r*r*a for a in h]+[r**b*c for b in range(4) for c in (1,y)]+[F(1,2)]
            S+=p[k]*dot(t,u)
        B=[pol(f[jj],x)+y*pol(f[jj+3],x) for jj in range(3)]
        assert S==dot(B,[F(1,9)-p[i],F(1,9)-p[j],1-p[i]-p[j]])
    for start,end in [(F(0),F(1)),(F(7,16),F(15,16)),(F(3,4),F(3,4))]:
        M=eng.transform(start,end)
        from math import isqrt
        lo,hi=[F(isqrt(int((1-u)*16)),4) for u in (end,start)]
        for j in range(9):
            z=F(j,8)
            for i in range(9):
                value=sum(comb(8,k)*z**k*(1-z)**(8-k)*row[i] for k,row in enumerate(M))
                assert value/M[0][0]==(lo+z*(hi-lo))**i
    assert not eng.positive_controls([1,1,1,1,-100,1,1,1,1])
print('Exact pair sums passed on 72 ordered pairs for the shared table engine.')
print('All 243 degree-eight transformation checks passed.')
with gzip.open(ROOT/'p725.gz') as fp:d=json.load(fp)
d['x'][36]=-1
try:cert.check(d['x'],10,v)
except AssertionError:pass
else:raise AssertionError('corrupted Gram pivot accepted')
b=json.loads(next((ROOT/'bands').glob('p725*.json')).read_text())
b['values']=[[0]*5 for _ in b['values']]
b['multipliers']=['0']*3
try:tables.verify(b,t)
except ArithmeticError:pass
else:raise AssertionError('zero table accepted')
print('Rejected negative Gram pivot and zero table.')
