"""Standalone rational replay. Python 3 -IS /absolute/path/verify.py [mutation]."""
from pathlib import Path
import gzip
import json
import sys
import zipfile
from itertools import combinations_with_replacement
from fractions import Fraction as Q
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p))
from cover import partition, vectors, B, corner_level, U
if not __debug__: raise RuntimeError("Run with assertions enabled")
TRIPLES=list(combinations_with_replacement(range(4),3))
def positive(a):
    x,y,z,xy,xz,yz=a
    return (x>0 and x*y>xy*xy and
            x*y*z+2*xy*xz*yz>x*yz*yz+y*xz*xz+z*xy*xy)

def certify(key,groups):
    W=corner_level(key)
    D,rows=vectors(key)
    assert all(sum(r[i]*r[j] for r in rows)==D**2*(i==j)
               for i in range(3) for j in range(3))
    total=0
    M=[[0]*6 for i in rows]
    for g,m,first,second in groups:
        assert 0<=g<len(TRIPLES) and m>0 and all(type(v) is int for v in (g,m,*first,*second))
        assert len(first)==len(second)==5
        a,b=([x,y,m-x-y,xy,xz,yz] for x,y,xy,xz,yz in (first,second))
        last=[m*(i<3)-x-y for i,(x,y) in enumerate(zip(a,b))]
        for label,slot in zip(TRIPLES[g],(a,b,last)):
            assert positive(slot),('slot',key,g)
            for i,v in enumerate(slot):M[label][i]+=v
        total+=m
    assert total>0
    # Inverse D_(1/3)(D_W(E)-alpha*M) = 3W E + (1-3W)cI/3
    #                                  - alpha*(3M - 2 tr(M)I/3).
    P=[]
    for r,mat in zip(rows,M):
        x,y,z=r
        targ=[x*x,y*y,z*z,x*y,x*z,y*z];c=sum(targ[:3]);t=sum(mat[:3])
        den=3*W.denominator*D**2*total*1000
        base=[(9*W.numerator*v+(W.denominator-3*W.numerator)*c*(j<3))*total*1000
              for j,v in enumerate(targ)]
        coef=[(9*v-2*t*(j<3))*D**2*W.denominator for j,v in enumerate(mat)]
        assert den>0
        P.append((base,coef))
    for numerator in (985,990,995,980,975,970,960,950,940,920,900,875,850,999,*range(998,800,-1)):
        if all(positive([x-numerator*y for x,y in zip(a,b)]) for a,b in P):return numerator
    raise AssertionError(('corner residual',key))

