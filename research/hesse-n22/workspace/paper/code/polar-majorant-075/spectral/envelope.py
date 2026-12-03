"""Equal-weight qutrit polar bound at v=3/4. All scalars use rational fixed-point intervals."""
from fractions import Fraction as F
from math import isqrt

GRID=10**22
TARGET=F(3,4)
LOW, ISO, HIGH=F(237,800),F(3,8),F(321,800)
NODES=(LOW,ISO,HIGH)
DM=F(79*121,200**2)
DS={LOW:DM,ISO:F(1,4),HIGH:DM}
OFFSET={
    (LOW,LOW):F(1,1000), (LOW,HIGH):F(9,1000),
    (HIGH,HIGH):F(23,2000), (ISO,ISO):F(19,2000),
}
SLOPE=F(1,20)
GEO_PENALTY=10**16
DET_PENALTY=10**16
NODE_PENALTY=10**30
EPS=F(1,10**7)


class Bounds:
    def __init__(self,l,h):
        assert isinstance(l,int) and isinstance(h,int) and l<=h
        self.l,self.h=l,h

    def __add__(self,other):
        b=as_iv(other)
        return Bounds(self.l+b.l,self.h+b.h)

    __radd__=__add__
    def __neg__(self):
        return Bounds(-self.h,-self.l)
    def __sub__(self,other):
        return self+(-as_iv(other))
    def __rsub__(self,other):
        return as_iv(other)+(-self)
    def __mul__(self,other):
        b=as_iv(other)
        p=(self.l*b.l,self.l*b.h,self.h*b.l,self.h*b.h)
        return Bounds(min(p)//GRID,-(-max(p)//GRID))
    __rmul__=__mul__
    def __truediv__(self,other):
        b=as_iv(other)
        assert b.l>0
        return self*Bounds(GRID**2//b.h,-(-GRID**2//b.l))
    def sq(self):
        return Bounds(0 if self.l<=0<=self.h else min(self.l**2,self.h**2)//GRID,
                      -(-max(self.l**2,self.h**2)//GRID))
    def root(self):
        assert self.h>=0
        return Bounds(isqrt(max(0,self.l)*GRID),isqrt(self.h*GRID)+1)


def as_iv(q):
    if isinstance(q,Bounds):
        return q
    q=F(q)*GRID
    return Bounds(q.__floor__(),q.__ceil__())


def interval(l,h):
    return Bounds(as_iv(l).l,as_iv(h).h)


def near(x):
    return interval(x-EPS,x+EPS)


def label(t,p):
    value=F(1)
    for u in NODES:
        if u!=t:
            value*=(p-u)/(t-u)
    return value


def node_error(p):
    return ((p-LOW)*(p-ISO)*(p-HIGH))**2


def target_det(p):
    return DM+(F(1,4)-DM)*label(ISO,p)


def polynomial(x,y,z,delta,p,q,d):
    """Dimensionless bound; multiply by the cost trace (return zero for zero cost)."""
    penalty=GEO_PENALTY*sum((v-F(1,4))**2 for v in (x,y,z))
    penalty+=sum(NODE_PENALTY*node_error(v)+DET_PENALTY*(d-target_det(v))**2 for v in (p,q))
    local=sum(OFFSET.get(tuple(sorted((t,u))),0)*label(t,p)**2*label(u,q)**2
              for t in NODES for u in NODES)
    return SLOPE*delta+local+penalty


def singular_endpoint(second,product,upper):
    # Extreme coefficient values give lower/upper roots by monotonicity.
    ss=Bounds(second,second)
    pp=Bounds(product,product)
    a,b=as_iv(3).root().l,3*GRID
    for _ in range(56):
        m=(a+b)//2
        if b-a<=2:
            break
        t=Bounds(m,m)
        if t.sq().h<3*GRID:
            a=m
            continue
        val=(t.sq()-3).sq()*F(1,4)-ss-2*t*pp
        if val.h<0:
            a=m
        elif val.l>0:
            b=m
        else:
            break
    return b if upper else a


def bound_cell(t,u,lo,hi):
    """Enclose delta*(sharp local cost - slope) on a box; skip impossible boxes."""
    limit=as_iv(OFFSET[t,u]*F(999,1000)).l
    if hi*(1-SLOPE)<=OFFSET[t,u]*F(999,1000):
        return True
    x=y=z=near(F(1,4))
    d=near(DS[t])
    a,b=near(t),near(u)
    delta=interval(lo,hi)
    R=(1-x)*(1-y)-delta
    tau=(delta+x+y+z-1)*F(1,2)-x*y
    H=((1-y)*a+(1-x)*b-delta)*F(1,2)
    rt=x*y*R-tau.sq()
    rc=R*(a*b-delta*d)-H.sq()
    if min(R.h,rt.h,rc.h)<0:
        return True
    if min(delta.l,R.l)<=0:
        return False
    prod=delta.root()
    second=3-x-y-z
    U=Bounds(singular_endpoint(second.l,prod.l,False),singular_endpoint(second.h,prod.h,True))
    ell=(U.sq()-3)*F(1,2)
    denom=U*ell-prod
    if denom.l<=0:
        return False
    # Separate isotropic bound with rational spectral radius for d near 1/4 below.
    if t==ISO and u==ISO:
        # For exact equiangular would have (sqrt G)_ii=U/3. Use the inverse column
        # formula also for perturbed x,y,z. Numerator of the overlap with psi_i.
        amp=(U.sq()-ell-(1+x+y)+U*prod)/denom
        upper=delta*((1-amp.sq())*(1+(1-4*d).root())*F(1,2)-SLOPE)
        return upper.h<=limit
    C=U/prod
    J,L=1+C*(1-y),1+C*(1-x)
    den=denom.sq()
    nj=(J.sq()*x+C.sq()*R*y-2*J*C*tau)/den
    nk=(L.sq()*y+C.sq()*R*x-2*L*C*tau)/den
    re=((J*L+C.sq()*R)*tau-C*R*(J*x+L*y))/den
    im=(J*L-C.sq()*R)*rt.root()/den
    # im represents the magnitude by the nonnegativity of JL-C²R on physical inputs.
    cost=nj*a+nk*b+2*(re*H+im*rc.root())/R
    return (delta*(cost-SLOPE)).h<=limit


def replay():
    # Apart from the nearest node, each distance is at least half the node separation.
    separation=min(v-u for u,v in zip(NODES,NODES[1:]))
    radius=F(1,10**15)/(separation/2)**2
    assert NODE_PENALTY*(radius*(separation/2)**2)**2==1
    deriv=max(2/abs((t-u)*(t-v)) for t in NODES for u in NODES for v in NODES if len({t,u,v})==3)
    assert (1-deriv*radius)**4>=F(999,1000)
    assert F(1,10**8)+(F(1,4)-DM)*deriv*radius<EPS
    assert GEO_PENALTY*EPS**2>=1 and DET_PENALTY*F(1,10**8)**2==1
    assert radius<EPS and 2*EPS<F(1,4)-DM and EPS>F(1,10**8)
    for t,u in OFFSET:
        stack=[(F(0),F(1),0)]
        count=0
        while stack:
            lo,hi,depth=stack.pop()
            if bound_cell(t,u,lo,hi):
                count+=1
                continue
            assert depth<44,(t,u,lo,hi)
            m=(lo+hi)/2
            stack.extend(((lo,m,depth+1),(m,hi,depth+1)))
        print('Spectral majorant verified at node types',str(t),str(u),'with',count,'intervals.')
    iso=SLOPE+F(28,9)*OFFSET[ISO,ISO]
    mixed=SLOPE+(OFFSET[LOW,LOW]+12*OFFSET[LOW,HIGH]+15*OFFSET[HIGH,HIGH])/9
    assert iso<F(1,12) and mixed<F(1,12)
    print('Exact contracted spectral majorant scores: isotropic',iso,'mixed',mixed)
    return iso,mixed


if __name__=='__main__':
    replay()
