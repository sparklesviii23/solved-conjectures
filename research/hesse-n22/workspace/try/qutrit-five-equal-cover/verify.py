"""Standalone rational replay. Python 3 -IS /absolute/path/verify.py [mutation]."""
from pathlib import Path
import gzip
import json
import sys
import zipfile
from itertools import combinations_with_replacement
from fractions import Fraction as Q
from functools import total_ordering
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

@total_ordering
class Quad:
    """Exact a+b sqrt(10); numerator sign by comparing squares."""
    def __init__(self,a,b=0): self.a,self.b=Q(a),Q(b)
    def __add__(self,other):
        t=field(other);return Quad(self.a+t.a,self.b+t.b)
    __radd__=__add__
    def __neg__(self):return Quad(-self.a,-self.b)
    def __sub__(self,t):return self+-field(t)
    def __rsub__(self,t):return field(t)+-self
    def __mul__(self,other):
        t=field(other);return Quad(self.a*t.a+10*self.b*t.b,self.a*t.b+self.b*t.a)
    __rmul__=__mul__
    def __eq__(self,other):
        t=field(other);return self.a==t.a and self.b==t.b
    def __lt__(self,other):
        d=self-field(other);a,b=d.a,d.b
        if b==0:return a<0
        if b>0:return a<0 and a*a>10*b*b
        return a<=0 or a*a<10*b*b
def field(t): return t if isinstance(t,Quad) else Quad(t)
def lift(mutation):
    c=Q(3,5);ell=1/c-1;g=Quad(-1,Q(1,2))
    assert (1+g)*(1+g)*(1-c)==1
    k=g*g*Q(1,5);a=(4+2*g*ell)*Q(1,5)
    assert a+k*ell==1
    hp=1/(5*c);hI=hp;hK=-hp/ell
    assert hp+3*hI+hK*ell==1
    # Combine D_B(C) with the explicit binary simulator H.
    odds=2*B*k if mutation!='cancel' else B*k
    den=1+odds
    assert B*k+odds*hK==0
    signal=B*a+odds*hp;white=(1-B)*Q(1,3)+odds*hI
    assert signal+3*white==den and odds>0
    claim=Q(7503,10000) if mutation!='overclaim' else Q(751,1000)
    assert signal>den*claim and claim>Q(3,4)
    return claim
def main():
    mode=sys.argv[1] if len(sys.argv)>1 else ''
    assert mode in ('','omit','slot','cancel','overclaim')
    leaves,keys,ct=partition()
    if p.is_file():
        with zipfile.ZipFile(p) as z:blob=z.read('corners.json.gz')
    else:blob=(p/'corners.json.gz').read_bytes()
    data=json.loads(gzip.decompress(blob))
    if mode=='omit':data.pop(next(iter(data)))
    if mode=='slot':next(iter(data.values()))[0][2][0]=-1
    assert set(data)=={','.join(map(str,k)) for k in keys}
    for key in keys:certify(key,data[','.join(map(str,key))])
    print("EXACT four-ray adaptive leaves",len(leaves),"vertices",len(keys),"leaf sides",sorted(set(s for _,s in leaves)),"/512; visibility",B)
    v=lift(mode)
    print("EXACT equal five-ray visibility >",v,"target 3/4; uncovered set empty")
if __name__=='__main__':main()
