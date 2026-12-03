"""Exact numerical and polynomial checks for Directional-costs.md."""
from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise RuntimeError("Run without -O")

class Interval:
    def __init__(self,lo,hi=None):
        self.lo=Q(lo); self.hi=Q(lo if hi is None else hi)
    def __add__(self,x):
        x=box(x);return Interval(self.lo+x.lo,self.hi+x.hi)
    __radd__=__add__
    def __neg__(self):return Interval(-self.hi,-self.lo)
    def __sub__(self,x):return self+-box(x)
    def __rsub__(self,x):return box(x)+-self
    def __mul__(self,x):
        x=box(x);p=[a*b for a in (self.lo,self.hi) for b in (x.lo,x.hi)]
        return Interval(min(p),max(p))
    __rmul__=__mul__
    def __truediv__(self,x):
        x=box(x);assert x.lo*x.hi>0
        return self*Interval(1/x.hi,1/x.lo)
    def __rtruediv__(self,x):return box(x)/self
    def sqrt(self):
        den=10**28
        assert self.lo>=0
        return Interval(Q(isqrt(int(self.lo*den**2)),den),
                        Q(isqrt(int(self.hi*den**2))+1,den))

def box(x):return x if isinstance(x,Interval) else Interval(x)
def enclosed(x,lo,hi):return Q(lo)<x.lo<=x.hi<Q(hi)

def pure_pole():
    # The numerator of tr[(rho-tI)^-1] at tr rho=1, tr rho²=t.
    for t in map(Q,range(3)):
        assert (1-t)/2-2*t+3*t*t==(3*t-1)*(2*t-1)/2
    assert Q(4,7)>Q(3,4)**2
    for n in range(4,10):
        m=min(8,n)
        k=Q(m,2*(m-1))
        assert k>=Q(4,7) and Q(2,3)*n/(n-1)>=k
    # y=tan²(theta); two squarings with positive sides on this bracket.
    def polynomial(y):return ((8*y-41)*y+28)*y-4
    lo,hi=Q(58,100),Q(59,100)
    assert polynomial(lo)>0>polynomial(hi)
    assert 24*hi*hi-82*lo+28<0
    for _ in range(90):
        mid=(lo+hi)/2
        if polynomial(mid)>0:lo=mid
        else:hi=mid
    y=Interval(lo,hi)
    assert (5*y-2).lo>0 and (1-y).lo>0
    tan=y.sqrt();c=1/(1+y).sqrt();s=c*tan
    p=box(Q(2,3)).sqrt()*c
    r=-box(Q(2,3)).sqrt()*s
    t=1/box(3).sqrt()
    j=p+s*t;k=r+c*t
    # a conjugation/swap-symmetric Helstrom minorant with tau=0.
    assert (p*t).lo>0 and (r*r-k*k-r*r*t/p).lo>0
    assert (j*j-p*(p-t)).lo>0 and (t*(p-t)).lo>0
    z=(p-t)*(p-t)+k*k
    assert z.hi<1-box(Q(8,9)).sqrt().hi
    assert enclosed(1-z,'.99353253641651','.99353253641652')
    tetra=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    for omitted in tetra:
        face=[r for r in tetra if r!=omitted]
        # Coordinates in units 1/(3 sqrt(3)), with center -omitted.
        assert all(sum(r[j] for r in face)==-omitted[j] for j in range(3))
        assert all(sum((3*r[j]+omitted[j])**2 for j in range(3))==24 for r in face)
        assert Q(24,27)==Q(8,9)
    assert enclosed(box(Q(8,9)).sqrt(),'.94280904158206','.94280904158207')
    # Four normalized cost/contact vectors as (axial, transverse) coefficients.
    assert Q(2,3)+Q(1,3)==1
    assert 4*Q(3,4)*Q(1,3)==2*Q(3,4)*Q(2,3)==1
    assert Q(2,3)-Q(1,3)==Q(1,3)
    print("Rank-one pole: universal sqrt(4/7); coplanar upper sqrt(8/9); irreducible four-label threshold in (0.99353253641651, 0.99353253641652).")

def benchmarks():
    x=1/box(3).sqrt();h=box(Q(2,3)).sqrt()
    v=(1+h)/(4-2*h);q=(1-v)/3;y=v*(1-h)+q*(1-2*h)
    s=v+q*(2*h-1);sf=2*y
    l=h/(2*h-(1-x));z=(1-l*l)/2
    assert 0<z.lo<=z.hi<Q(1,2)
    H=1-(1-x)*z+h*l
    steered=v+3*v*(H-2*h*(1-z)-(1-h))/(2*s+sf)
    assert enclosed(steered,'.84863876684515','.84863876684517')
    # Flagged Hesse exact singular values, from the fixed milestone.
    import verify_threshold as seed
    e,m,h=[Interval(*pair) for pair in (seed.d,seed.m,seed.h)]
    u=(h+m)/(3-e);t=(4*u*u-1)/3
    assert 0<u.lo<=u.hi<1 and enclosed(t,'.78233002283305','.78233002283306')
    assert (e-e*e/3).lo>0
    # Rare example with epsilon=1/10 and isotropic ordinary costs.
    eps=Q(1,10)
    assert 1-3*eps**2/(2*(2+eps**2))>Q(99,100)
    print("Steered rare-label, flagged-tetrahedron, and four-dimensional tilt checks passed.")

def general_tilt():
    # Three coordinate polar columns and a rational singular vector q.
    # The projected target matrix I-qq*/2 is positive with this least axis.
    q=(Q(1,3),Q(2,3),Q(2,3))
    assert sum(t*t for t in q)==1
    c,s=Q(3,5),Q(4,5)
    rows=((1,-2,3,4),(2,3,-1,2),(-2,1,4,1),(1,3,-2,4))
    # Each cost is the outer product of the indicated row. Both signs
    # are admissible physical phases. All costs mix pivot and plane.
    D=Z0=Z1=0
    for j,row in enumerate(rows[:3]):
        rq=sum(v*w for v,w in zip(q,row))
        f=row[3]; a=q[j]; b=row[j]-a*rq
        D+=b*b+2*c*a*b*rq+a*a*(c*c*rq*rq+s*s*f*f)
        Z0+=a*b*f
        Z1+=a*a*rq*f
    pivot=rows[3]
    rq=sum(v*w for v,w in zip(q,pivot)); f=pivot[3]
    D+=s*s*rq*rq+c*c*f*f
    Z1-=rq*f
    for sign in (-1,1):
        cols=[tuple(int(i==j)+(c-1)*q[i]*q[j] for i in range(3))+
              (sign*s*q[j],) for j in range(3)]
        cols.append(tuple(-sign*s*t for t in q)+(c,))
        dot=lambda u,v: sum(a*b for a,b in zip(u,v))
        assert all(dot(u,v)==int(i==j) for i,u in enumerate(cols)
                   for j,v in enumerate(cols))
        assert sum(dot(u,row)**2 for u,row in zip(cols,rows))==D+2*sign*s*(Z0+c*Z1)
    assert Z0+c*Z1!=0

def global_bounds():
    # Fixed inputs; the archive replays their separate Bernstein checker.
    rows=[(3,Q(74377460209,112500000000),31235866817,225000000000,7,7382,41134),
          (4,Q(28555848226133,51200000000000),2814864813881,24000000000000,Q(61,10),7684,39693)]
    for d,w,hnum,hden,R,L0,K0 in rows:
        h=Q(hnum,hden);L=Q(L0,10000);K=Q(K0,10000)
        coeff,scale = {
            3: ([-40946496,70214677,189689399,101126280,-78164657,-36529895,3101932],9985),
            4: ([-32327674,54527537,156613169,83124848,-61567614,-28609282,2391429],9994),
        }[d]
        a,b,c,e,f,_,g = [Q(i*scale,10**12) for i in coeff]
        base=2*c/d+(-4*e+2*f+6*g)/d**2
        if d==4:
            base+=3*(Q(1,3)-3*a/4-b/16)/32
        assert w==base and h==Q(1,3)+a*(3-Q(3,d))+b*(1-Q(1,d*d))
        for s in (1,R):
            assert 4*(s*L+K)**3 < 27*s*K*K
        eta=3*h*L/d**4
        v=w/(1-eta)
        assert (1-v)*(d-1+R)>=d
        assert v > {3:Q(663651,10**6),4:Q(558320,10**6)}[d]
        print("Unrestricted dimension",d,"visibility",v)

def verify():
    pure_pole()
    benchmarks()
    general_tilt()
    global_bounds()
if __name__=="__main__":verify()
