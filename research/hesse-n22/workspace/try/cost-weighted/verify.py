"""Exact rational replay of the cost-weighted pivot and anisotropy estimates."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from zipfile import ZipFile
import json
import sys

def sqrt_lower(x):
    scale=10**19
    return Q(isqrt(x.numerator*scale**2//x.denominator),scale)

def root_upper(x,k):
    # Dyadic enclosure using monotonicity, valid also for large integer k.
    lo,hi=Q(1),max(Q(1),x)
    for _ in range(40):
        m=(lo+hi)/2
        if m**k>=x:hi=m
        else:lo=m
    return hi

def plant(d,v,w,k,n=None,h=None):
    R=d/(1-v)-d+1
    r=sqrt_lower(R)+Q(1,10**19)
    mass=4*d*r/((n or d*d)*(1+r)**2)
    K=(1+(d-2)*w)/(d-1)
    L=root_upper(R,k)
    ell=(1-w)/(d-1)
    z=h if h is not None else Q('.346') if d==3 else Q('.32')
    V=z*z/(2-z)
    U=2*(1-z)*(sqrt_lower(1-z)+Q(1,10**19))/(2-z)
    # K increases with w and ell decreases. This trial uses the certified
    # w itself as the implemented visibility (extra depolarization is allowed).
    assert 0<z<1 and r*r>=R and L**k>=R
    cost=K*U*L*v*(1-mass)+ell*(d-1/L)+(K*V-ell)*(L if K*V>ell else 1/L)
    assert cost<1-v,(d,float(cost),float(1-v))
    return v

def full_power(d,v,w):
    # Optimize the linear tangent so its coefficient of the unknown
    # aggregate cost is <=0, then drop that nonpositive contribution.
    K=(1+(d-2)*w)/(d-1)
    ell=(1-w)/(d-1)
    z=(sqrt_lower(ell*ell+8*ell*K)-ell)/(2*K)
    assert K*z*z/(2-z)<=ell
    U=2*(1-z)*(sqrt_lower(1-z)+Q(1,10**19))/(2-z)
    R=d/(1-v)-d+1
    umax=(R-1)**2/(4*R)
    cu=K*U*v*(d+1)/4-(1-v)/d
    cz=3*K*U*v/4-ell+(1-v)/d
    assert cz>=0 and cu+cz>=0
    assert K*U*v*(1-Q(1,d))+ell*(d-1)+(cu+cz)*umax<1-v
    return v

def geometry():
    # Tangent certificate for x/sqrt(1-x). With x=1-u^2,
    # base point 1-h^2, the cleared tangent remainder is a square.
    for u in map(Q,range(5)):
        for h in map(Q,range(5)):
            lhs=2*h**3*(1-u*u)-2*u*h*h*(1-h*h)-u*(1+h*h)*(h*h-u*u)
            assert lhs==(h-u)**2*(2*h+u+h*h*u)
    # Symmetrizing the cost-biased assigned-trace correction is a graph Laplacian.
    for a,b,H,J in ((Q(a),Q(b),Q(H),Q(J)) for a in range(2) for b in range(2)
                     for H in range(2) for J in range(2)):
        assert H*a+J*b-H*b-J*a==(H-J)*(a-b)
    # Clearing the products in the support bound and its variance denominator.
    for d in (3,4):
        for a in map(Q,range(3)):
            for b in map(Q,range(3)):
                assert (2*a*b+(1-Q(1,d))*(a-b)**2)==(1-Q(1,d))*(a*a+b*b)+2*a*b/d
        assert (Q(d-1,d)**2+Q(1,d)**2)-Q(1,d)==Q((d-1)*(d-2),d*d)
        for L in map(Q,range(3)):
            assert L**2+(1-L)**2/(d-2)==Q(1,d-1)+(d-1)*(L-Q(1,d-1))**2/(d-2)

def bounds(d,v,u):
    # Weighted top eigenvalue L in [1/(d-1),1]. Where both sloping
    # bounds are <=v, the floor v is the exact scalar-envelope minimum.
    left=(1-v)/((d-1)*(1-u))
    pstar=Q((d-1)**2+1,d*d)+(1-Q(1,d*d))*v*v
    rad=(pstar-Q(1,d-1))*(d-2)/(d-1)
    right_lower=Q(1,d-1)+sqrt_lower(rad)
    assert Q(1,d-1)<left<right_lower<1
    return left,rad

def middle():
    # Equal-trace qutrit costs on a pair of tight contact and dominant-ray frames.
    w=sqrt_lower(Q(2,3)); u=Q('.757')
    # Linear bounds on the whole interval obtained by averaging the exact planted effects.
    intercept=(1+w)/4
    slope=(3*w-1)/4
    alpha=(u-intercept)/(1-u+slope)
    assert 0<alpha<1 and u-(1-u)*alpha>Q('.631')
    # Arbitrary traces under binary failure, with power-biased pivots.
    for target,defect in [(Q('.6348'),Q(0)),(Q('.63'),Q('.001'))]:
        R=3/(1-target)-2
        L=root_upper(R,1024)
        # Polar passes up to alpha0. The anti-ray loss decreases beyond it.
        alpha0=(u-target)/(1-u)
        assert w*L/2>(1-w)/(4*L)
        cost=w*L*(1-alpha0)/2+(1-w)/2*(3-(3-alpha0)/(2*L))+4*defect
        assert 3*cost/(4-L)<1-target
    return float(alpha),float(u-(1-u)*alpha)

def main():
    if not __debug__:raise RuntimeError('enable assertions')
    from verify_dual_polar import certify_weights
    with ZipFile(sys.argv[0]) as z: data=json.loads(z.read('constants.json'))
    from algebra import run as algebra
    algebra()
    geometry()
    w=sqrt_lower(Q(2,3))
    # Unrestricted qubit coefficient via a smallest dot product <=-1/3
    # among at most four contact Bloch vectors with mean zero.
    assert Q(1,4)-Q(3,4)/3==0 and (1+Q(1,3))/2==Q(2,3)
    for row in data:
        d=row['dimension'];v=Q(row['bound']);u,a,b=map(Q,row['polar'])
        plant(d,v,w,row['exponent_denominator'])
        print('Exponent-one pivot with binary fallback',full_power(d,Q('.47638' if d==3 else '.41872'),w))
        count_bounds={3:{4:'.6847',5:'.6500',6:'.6280',7:'.6129',8:'.6020'},
                      4:{5:'.5899',6:'.5640',12:'.5072',14:'.5000'}}
        K=(1+(d-2)*w)/(d-1)
        for n,t in count_bounds[d].items():
            t=Q(t)
            plant(d,t,w,1024,n,1-t/K)
        certify_weights(d,u,a,b)
        left,rad=bounds(d,v,u)
        print('Dimension',d,'unrestricted pivot + binary and combined floor',v,
              'flat interval for weighted top eigenvalue',float(left),
              float(Q(1,d-1)+sqrt_lower(rad)))
        w=v
    print('Paired tight qutrit frames, crossing and guarantee',middle())
    from diagnostic import run
    run()
if __name__=='__main__':main()
