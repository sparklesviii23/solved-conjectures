# (c) 2026 Vlad-Andrei Pomirleanu
"""Proper cross-covariance orientation and supervision of a single vote."""

import itertools
import numpy as np
import pytest
from theta.loss import polarity_target,polarity_cost
from theta.flow import _vjp


@pytest.mark.parametrize("n",(4,13,51,86))
def test_direction(device,n):
    o=device
    rng=np.random.default_rng(942+n)
    x=rng.standard_normal((n,3),dtype=np.float32)
    y=x@np.array([[0,1,0],[0,0,-1],[-1,0,0]],np.float32)+1.
    a,b=o.array(x),o.array(y)
    z=polarity_target(o,a,b,.001).item()
    assert 0<z<=1. and abs(polarity_target(o,b,a,.001).item()-z)<1.e-6
    assert abs(polarity_target(o,-a,b,.001).item()+z)<1.e-7
    assert abs(polarity_target(o,2.*a,4.*b,.001).item()-z)<1.e-6
    assert polarity_target(o,a,b*0.,.001).item()==0.


@pytest.mark.parametrize("n",(4,7,9,13))
def test_aggregate(n):
    rng=np.random.default_rng(799+n)
    x,y=rng.standard_normal((2,n,3))
    def triple(x,t):
        i,j,k,l=t
        return np.linalg.det(x[[j,k,l]]-x[i])
    total=sum(triple(x,t)*triple(y,t) for t in itertools.combinations(range(n),4))
    exact=n*np.linalg.det((x-x.mean(0)).T@(y-y.mean(0)))
    assert np.isclose(total,exact,rtol=1.e-12,atol=1.e-12)


@pytest.mark.parametrize("far",(False,True))
def test_smooth_vote(device,far):
    o=device
    x=o.array(np.random.default_rng(61).normal(size=(42,3)).astype("f"))
    mask=o.array(np.full(42,far))
    b=dict(initial=x,other=-x,coarse=(None,None,mask),angle_weight=.25,
           signed_floor=.001,signed_near=.001,signed_far=.04)
    sigma=.011 if far else .001
    def objective(t):
        return polarity_cost(o,b,dict(polarity=t*sigma),x)
    u=o.array(np.array(.5,dtype="f"))
    y,(dx,)=_vjp(o,objective,[u],u*2.)
    correct=polarity_target(o,x,x,.001).item()
    assert abs(y.item()-(np.sqrt(1.25)-.5*correct))<1.e-6
    assert abs(dx.item()-(.5/np.sqrt(1.25)-correct))<1.e-6
    assert objective(-u).item()>y.item()>0.

