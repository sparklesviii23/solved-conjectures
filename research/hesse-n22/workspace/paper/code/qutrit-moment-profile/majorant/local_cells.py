"""Outward-rounded pointwise envelope on widened node boxes."""
from envelope import Bounds, as_iv, interval, singular_endpoint, DS, OFFSET, SLOPE, ISO, F


def bound_cell(t,u,lo,hi,radius):
    """Enclose delta*(sharp local cost - slope) on a box; skip impossible boxes."""
    limit=as_iv(OFFSET[t,u]*F(999,1000)).l
    if hi*(1-SLOPE)<=OFFSET[t,u]*F(999,1000):
        return True
    x=y=z=interval(F(1,4)-radius,F(1,4)+radius)
    d=interval(DS[t]-radius, min(F(1,4),DS[t]+radius))
    a,b=interval(t-radius,t+radius),interval(u-radius,u+radius)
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


