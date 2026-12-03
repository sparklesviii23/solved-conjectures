"""Standalone verifier for the continuous two-pair boundary family."""
import gzip
import json
import sys
import zipfile
from itertools import combinations_with_replacement
from fractions import Fraction as F
from enclose import I
from geometry import CORNER_LEVEL, LOW, HIGH, VERTICES, curvature_budget, effects

TRIPLES=tuple(combinations_with_replacement(range(5),3))
CLAIM=F(4207,5000)  # 0.8414

def minors(a):
    x,y,z,p,q,r=a
    return x, x*y-p*p, x*y*z+2*p*q*r-x*r*r-y*q*q-z*p*p

def marginal(groups):
    mats=[[0]*6 for _ in range(5)]
    total=0
    for g,m,first,second in groups:
        assert all(type(v) is int for v in (g,m,*first,*second))
        assert 0<=g<len(TRIPLES) and m>0 and len(first)==len(second)==5
        a,b=([x,y,m-x-y,p,q,r] for x,y,p,q,r in (first,second))
        third=[m*(i<3)-x-y for i,(x,y) in enumerate(zip(a,b))]
        for label,slot in zip(TRIPLES[g],(a,b,third)):
            assert min(minors(slot))>0, 'nonpositive slot'
            mats[label]=[x+y for x,y in zip(mats[label],slot)]
        total+=m
    assert total>0
    return [[F(v,total) for v in mat] for mat in mats]

def corner_data(weights,groups,flip=False):
    a,b,d,e=weights
    traces=[1-a,1-b,sum(weights)-1,1-d,1-e]
    assert sum(traces)==3 and min(traces)>0 and max(traces)<=1
    E=effects(tuple(map(I.box,weights)),lambda x:x.sqrt(),flip)
    for k in range(6):
        diff=sum(A[k] for A in E)-int(k<3)
        assert diff.l<=0<=diff.h, 'frame normalization'
    w=CORNER_LEVEL
    base=[[3*w*s+(1-3*w)*c*(j<3)/3 for j,s in enumerate(row)]
          for row,c in zip(E,traces)]
    coef=[[3*s-F(2,3)*sum(row[:3])*(j<3) for j,s in enumerate(row)]
          for row in marginal(groups)]
    return base,coef

def accepts(data,alpha):
    assert 0<alpha<1
    base,coef=data
    for a,b in zip(base,coef):
        res=[x-alpha*y for x,y in zip(a,b)]
        if any(m.l<=0 for m in minors(res)):
            return False
    return True

def choose_alpha(weights,groups):
    data=corner_data(weights,groups)
    for n in (9965,9975,9985,9950,9990,9940,9920,9900,*range(9999,9500,-5)):
        if accepts(data,F(n,10000)):return n
    raise AssertionError('no certified residual')

def main():
    if not __debug__:raise RuntimeError('Assertions required')
    mode=sys.argv[1] if len(sys.argv)>1 else ''
    assert mode in ('','omit','slot','sign','residual','overclaim')
    assert LOW==F(19,50) and HIGH==F(21,50)
    assert 0<2*LOW<=2*HIGH<1 and 0<4*LOW-1<=4*HIGH-1<1
    with zipfile.ZipFile(sys.argv[0]) as z:
        records=json.loads(gzip.decompress(z.read('corners.json.gz')))
    if mode=='omit':records.pop()
    if mode=='slot':records[0][1][0][2][0]=-1
    if mode=='residual':records[0][0]=10000
    assert len(records)==len(VERTICES)==16
    for vertex,(n,groups) in zip(VERTICES,records):
        assert type(n) is int and accepts(corner_data(vertex,groups,mode=='sign'),F(n,10000))
    print('EXACT corner visibility', CORNER_LEVEL, 'at all',len(VERTICES),'cube vertices')
    error=curvature_budget()
    min_trace=1-HIGH  # Only the four paired effects have a nonzero interpolation error.
    v=CORNER_LEVEL*min_trace/(min_trace+9*CORNER_LEVEL*error)
    target=F(17,20) if mode=='overclaim' else CLAIM
    assert v>target>F(3,4)
    print('EXACT operator error <=',error)
    print('EXACT guaranteed visibility >=',v,'>',target,'> 3/4; uncovered set empty within the two-pair family')
if __name__=='__main__':main()
