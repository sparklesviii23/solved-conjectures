"""Replay the two-qubit-block simulation with exact integer and interval arithmetic."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import gzip
import io
import json
import math
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from cs_cone import V, E, pass_table

S = 10**32
D = 10**9
BASE = Path(__file__).resolve().parent


class Interval:
    """A closed interval on the 1/S lattice."""
    def __init__(self,lo,hi):
        self.lo,self.hi=lo,hi

    def __neg__(self):
        return Interval(-self.hi,-self.lo)

    def __add__(self,other):
        return Interval(self.lo+other.lo,self.hi+other.hi)

    def __sub__(self,other):
        return self+(-other)

    def __mul__(self,other):
        vals=[a*b for a in (self.lo,self.hi) for b in (other.lo,other.hi)]
        return Interval(min(vals)//S,-((-max(vals))//S))

    def __truediv__(self,other):
        assert other.lo>0
        vals=[(a*S,b) for a in (self.lo,self.hi) for b in (other.lo,other.hi)]
        return Interval(min(a//b for a,b in vals),max(-((-a)//b) for a,b in vals))

    def sqrt(self):
        assert self.lo>=0
        return Interval(math.isqrt(self.lo*S),1+math.isqrt(self.hi*S))


def rat(x):
    x=F(x)
    return Interval(x.numerator*S//x.denominator,-((-x.numerator*S)//x.denominator))


ZERO,ONE,TWO=map(rat,range(3))


def atan_bounds(r):
    x=F(1,r)
    a=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(30))
    return a,a+x**61/61


def cos_bounds(n):
    al,ah=atan_bounds(5)
    bl,bh=atan_bounds(239)
    pi_lo,pi_hi=16*al-4*bh,16*ah-4*bl
    assert 3<pi_lo<pi_hi<4
    def cos_sum(x):
        return sum((-1)**k*x**(2*k)/math.factorial(2*k) for k in range(12))
    a=cos_sum(pi_hi/n);b=cos_sum(pi_lo/n)+(pi_lo/n)**24/math.factorial(24)
    return Interval(rat(a).lo,rat(b).hi)


def angles(n):
    c=cos_bounds(n)
    s=(ONE-c*c).sqrt()
    x,y=ONE,ZERO
    result=[]
    for _ in range(2*n):
        result.append((x,y))
        x,y=x*c-y*s,x*s+y*c
    return result


def within20(exact,stored):
    assert (stored-20)*S <= D*exact.lo <= D*exact.hi <= (stored+20)*S


def verify_table(weights,vectors,signal,data):
    n=len(weights)
    assert len(vectors)==n and len(data)==7*n*(n-1)//2
    assert all(type(x) is int for x in data) and pass_table(data)
    rows=[[0]*4 for _ in range(n)]
    for j,(i,k) in enumerate(combinations(range(n),2)):
        w=data[7*j]
        for label,offset in ((i,1),(k,4)):
            endpoint=data[7*j+offset:7*j+offset+3]
            for t,value in enumerate([w,*endpoint]):
                rows[label][t]+=value
    for i in range(n):
        within20(weights[i],rows[i][0])
        for t in range(3):
            within20(signal*weights[i]*vectors[i][t],rows[i][1+t])


def read(name):
    return (BASE/name).read_bytes()


def check():
    theta=angles(26)
    phi=angles(32)
    high,low=rat(F(7848,10000)),rat(F(7841,10000))
    # Correcting weights by 40/D and endpoint Bloch vectors by 20/D changes
    # the operator norm of the normalized two-column contraction by <210/D.
    assert (20/E)**2+F(400)/V < 210**2
    planar=iter(json.loads(read('cs_planar.json')))
    np=0
    for a in range(1,26):
        for b in range(a,26):
            c=52-a-b
            if not b<=c<26:continue
            key,data=next(planar)
            assert key==[a,b,c]
            h=[theta[i][1] for i in (b,c,a)]
            den=h[0]+h[1]+h[2]
            weights=[TWO*t/den for t in h]
            vectors=[(*theta[t],ZERO) for t in (0,a,a+b)]
            verify_table(weights,vectors,high,data)
            np+=1
    assert np==56 and next(planar,None) is None

    half={tuple(key):data for key,data in json.loads(read('cs_half.json'))}
    assert len(half)==6
    lowcount=count=nextra=0
    pairs=[(a,b) for a in range(1,26) for b in range(a,26-a)]
    with gzip.GzipFile(fileobj=io.BytesIO(read('cs_edges.gz'))) as records:
        for (u,v),(x,y) in combinations_with_replacement(pairs,2):
            h=[theta[t][1] for t in (u,v,x,y)]
            aa=theta[u+v][1]/(h[0]+h[1])
            bb=theta[x+y][1]/(h[2]+h[3])
            ws=[TWO*bb/(aa+bb)*h[1-i]/(h[0]+h[1]) for i in (0,1)]
            ws.extend(TWO*aa/(aa+bb)*h[5-i]/(h[2]+h[3]) for i in (2,3))
            def directions(fold):
                co,si=phi[fold]
                return [(h[0],ZERO,theta[u][0]),(-h[1],ZERO,theta[v][0]),
                        (h[2]*co,h[2]*si,-theta[x][0]),(-h[3]*co,-h[3]*si,-theta[y][0])]
            lower=set()
            for m in range(1,16):
                key,flag,data=json.loads(next(records))
                assert key==[u,v,x,y,m] and flag in (0,1)
                verify_table(ws,directions(2*m),low if flag else high,data)
                count+=1
                if flag:
                    lowcount+=1
                    lower.update((2*m-1,2*m+1))
            for m in sorted(lower):
                verify_table(ws,directions(m),low,half.pop((u,v,x,y,m)))
                nextra+=1
        assert next(records,None) is None
    assert count==183690 and lowcount==3 and nextra==6 and not half
    # Polygon interpolation uses cos(pi/52). Fold interpolation uses a
    # further cos(pi/64) or cos(pi/128) on the refined neighboring intervals.
    mesh=min((high*cos_bounds(52)*cos_bounds(64)).lo,(low*cos_bounds(52)*cos_bounds(128)).lo)
    assert F(mesh,S)>V
    improved=F(782441,10**6)
    mass=(1-improved)/(1-V)
    qubit=F(81649,100000)
    assert qubit**2<F(2,3)
    assert 0<mass<1 and mass*F(mesh,S)+(1-mass)*qubit>improved
    assert improved>F('0.78233002283306')
    # Absolute perturbation theorem, including arbitrarily small split labels.
    eta,beta=F(3,10**6),F(1,10**6)
    lam=V/improved
    assert eta*beta==F(3,10**12) and beta<1-lam
    assert (1+beta)**2*(1-beta)>1
    assert lam*(8*improved-1)*(eta+3*beta)+7*beta/(4-beta)<(1-lam)/4
    print('Absolute off-block norm sum up to 3/10^12 passes at',V)
    print(f'Checked {np} planar nodes, {count} nonplanar nodes, {nextra} half-step nodes.')
    print('All 2+2 reducible ququart inputs simulate at',improved,'above flagged Hesse.')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    check()
