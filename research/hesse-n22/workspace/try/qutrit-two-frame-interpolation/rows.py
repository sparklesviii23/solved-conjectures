"""Exact check of row inclusions in the stored D=12 T generators."""
from fractions import Fraction as F
import gzip
from itertools import permutations, combinations
import json
from pathlib import Path

if not __debug__:
    raise ValueError('Run without -O')
root=Path(__file__).resolve().parents[1]
with gzip.open(root/'qutrit-residual-compression'/'v763.gz') as f:
    spec=json.load(f)['triples']
idx=tuple(range(3))
pairs=list(combinations(idx,2))
def edges(*terms):
    return tuple(sorted(4*a+b for a,b in terms if a!=b))
def adj(j,i):
    # adj(G)[j,i] = cofactor[i,j]
    for perm in permutations(k for k in idx if k!=j):
        yield edges(*zip((k for k in idx if k!=i),perm))
det=[edges(*enumerate(p)) for p in permutations(idx)]
for i,n in enumerate([8,5,4]):
    mode,slot,_,tags,sub,rows,_=spec[n]
    assert (mode,slot,tags,sub)==('T',0,[1,2,3],[])
    assert all(not t and len(a)==1 for t,a,e in rows)
    have={(a[0],tuple(sorted(e))) for t,a,e in rows}
    assert (i,()) in have
    need=set()
    for j in idx:
        for e in adj(j,i):
            need.add((j,e))
            for a,b in pairs:
                need.add((j,tuple(sorted(e+edges((a,b),(b,a))))))
        for e in det:
            need.add((j,tuple(sorted(e+edges((j,i))))))
            if i==j:
                for a,b in pairs:
                    need.add((i,tuple(sorted(e+edges((a,b),(b,a))))))
    assert need<=have, need-have
    print('charge',i,'block',n,'available',len(have),'used',len(need),
          'max edges',max(len(e) for j,e in need))

def selectors(xx):
    return [3*(x-F(1,4))-F(9,5)*(sum(xx)-F(3,4)) for x in xx]
assert selectors([F(1,4)]*3)==[0]*3
for i in idx:
    indicator=[int(i==j) for j in idx]
    assert selectors([F(t,3) for t in indicator])==indicator
# Bound the smaller root and the sign before squaring.
lo,hi=F(6718,100000),F(6719,100000)
x0,x1=F(57735,100000),F(57736,100000)
assert x0*x0<F(1,3)<x1*x1
def g(x,q):
    return (1-(3+x)*q)**2-F(2,3)*(1-2*q)
assert 1-(3+x1)*hi>0
assert g(x1,lo)>0 and g(x0,hi)<0
assert 2*(3+x0)*(1-(3+x1)*hi)>F(4,3)
# T = 3+6t > 6, T(T-6)^2 = 24
t0=3+6*(1-3*hi)
assert t0>6 and t0*(t0-6)**2>24
print('selectors exact, q in',lo,hi,'and 1-3q >',1-3*hi,'> t_H')
print('PASS')
