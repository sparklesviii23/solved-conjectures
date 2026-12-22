# (c) 2026 Vlad-Andrei Pomirleanu
"""Geometric controls for the training-fold body translation experiment."""

import pytest
import numpy as np
from theta.body_response import field,response
from ribbon_motion import solve,statistics


def sample(n,seed):
    rng=np.random.default_rng(seed)
    x=rng.standard_normal((n,3),dtype=np.float32)*7.
    p=np.eye(n,dtype=np.float32)
    p[:4,:4]=.25
    p[5:13,5:13]=.125
    return x,p


@pytest.mark.parametrize("n",(20,45,64,85,128))
def test_proper_response(n):
    x,p=sample(n,n)
    q=np.array([[0,1,0],[0,0,-1],[-1,0,0]],dtype=np.float32)
    y=field(x,p)
    z=field(x@q+np.array((3.,-4.,2.),np.float32),p)
    assert y.dtype==np.float32 and y.shape==(n,3,30)
    assert np.max(np.abs(y.mean(0)))<2.e-5
    assert np.all(y[:4]==y[0]) and np.all(y[5:13]==y[5])
    assert np.max(np.abs(z-q.T@y))<6.e-5
    odd=(np.arange(30)>=6)&(np.arange(30)%6>=4)
    reversed_=field(-x,p)
    assert np.array_equal(reversed_[...,odd],y[...,odd])
    assert np.array_equal(reversed_[...,~odd],-y[...,~odd])


@pytest.mark.parametrize("kind",("orthogonal","torsion","even","free","axial","chords"))
def test_penalized_solve(kind):
    x,p=sample(63,291)
    y=2.*x-x.mean(0)
    terms=statistics(x,[dict(X=y)],p,4)
    c=solve(terms,kind)
    assert c.shape==(30,) and np.all(np.isfinite(c))
    q=response(dict(initial=x,other=-x,contour=(None,None,p)),12.*c)
    assert q.shape==(2,63,3)
    assert np.max(np.linalg.norm(q,axis=-1))<=6.+1.e-5
    assert np.all(q[:,:4]==q[:,0:1]) and np.all(q[:,5:13]==q[:,5:6])


def test_degenerate_centers():
    x=np.zeros((53,3),dtype=np.float32)
    p=np.full((53,53),1./53,dtype=np.float32)
    assert not field(x,p).any()
    with pytest.raises(ValueError):
        field(x,p[:-1])

