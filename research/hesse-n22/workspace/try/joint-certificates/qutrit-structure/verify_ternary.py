"""All three-outcome qutrit POVMs at visibility 351/400. Standard library."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json

SCALE = 10**32
N = 256
V = F(351,400)
B = F(877567,1000000)


class I:
    """Closed dyadic-independent, fixed decimal denominator interval."""
    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = F(lo if hi is None else hi)
        assert self.lo <= self.hi

    def __add__(self, rhs):
        rhs = iv(rhs)
        return I(self.lo+rhs.lo, self.hi+rhs.hi)
    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, rhs):
        return self + (-iv(rhs))

    def __rsub__(self, lhs):
        return iv(lhs) + (-self)

    def __mul__(self, rhs):
        rhs = iv(rhs)
        values = [x*y for x in (self.lo,self.hi) for y in (rhs.lo,rhs.hi)]
        return I(min(values),max(values))
    __rmul__ = __mul__

    def __truediv__(self, rhs):
        rhs = iv(rhs)
        assert rhs.lo > 0
        return self*I(1/rhs.hi,1/rhs.lo)

    def sqrt(self):
        assert self.lo>=0
        def root(x):
            return isqrt(x.numerator*SCALE**2//x.denominator)
        return I(F(root(self.lo),SCALE),F(root(self.hi)+1,SCALE))

    def round_out(self):
        return I(F(self.lo*SCALE//1,SCALE),F(-((-self.hi*SCALE)//1),SCALE))

    def absmax(self):
        return max(abs(self.lo),abs(self.hi))


def iv(x):
    return x if isinstance(x,I) else I(x)


def roots():
    c = I(0) # cos(pi/2)
    for _ in range(6):
        c = ((1+c)/2).sqrt()
    s = (1-c*c).sqrt() # sin(pi/128)
    assert ((1+c)/2).sqrt().lo > V/B
    row = [(I(1),I(0))]
    for _ in range(N-1):
        a,b = row[-1]
        row.append(((a*c-b*s).round_out(),(a*s+b*c).round_out()))
    return row


def positive(block):
    t,x,y,f = map(iv,block)
    # The plane data represent (t I + x sigma_z + y sigma_x)/2.
    assert f.lo>0 and t.lo>0 and t.lo**2>x.absmax()**2+y.absmax()**2


def verify():
    assert B <= V+2*(1-V)/3
    points = roots()
    nodes = json.loads(Path(__file__).with_name('ternary_nodes.json').read_text())
    nodes = {(a,b):record for a,b,record in nodes}
    required = {(a,b) for a in range(1,N//2) for b in range(1,N//2)
                if a<=N-a-b<N//2}
    assert nodes.keys()==required
    for (a,b),data in nodes.items():
        assert len(data)==13
        third=N-a-b
        cos_sin=[points[k] for k in (0,a,a+b)]
        areas=[points[k][1] for k in (b,third,a)]
        c=[2*x/sum(areas) for x in areas]
        target=[]
        for i in range(3):
            flag=int(i==0)
            noise=(1-V)*(c[i]+flag)/3
            u,v=cos_sin[i]
            target.append([V*c[i]+2*noise,B*c[i]*u,B*c[i]*v,V*flag+noise])
        nums=[F(x,10**10) for x in data]
        mu,first,line,z=nums[:3],nums[3],nums[4:7],nums[7:]
        lam=1-sum(mu)
        assert min(lam,*mu)>0
        traces=[first,c[0]+1-lam-first,c[1]-lam-3*mu[0]+first]
        for m,(i,j) in enumerate(((0,1),(0,2),(1,2))):
            part=[traces[m]-line[m],z[2*m],z[2*m+1],line[m]]
            other=[2*mu[m]-part[0],-part[1],-part[2],mu[m]-part[3]]
            for slot,block in ((i,part),(j,other)):
                positive(block)
                target[slot]=[x-y for x,y in zip(target[slot],block)]
        for block in target:
            positive(block)
        # Ternary traces equal lam by the definitions of the three traces.
        # Its sum equals lam I as the Bloch directions with weights c close.
    print(f'All {len(nodes)} planar vertices passed. Every three-label qutrit POVM simulates at {V}.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    verify()
