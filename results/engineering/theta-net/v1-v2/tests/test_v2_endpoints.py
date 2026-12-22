# (c) 2026 Vlad-Andrei Pomirleanu
"""Exact tests of the rank-three endpoint reduction and its pullback."""

import numpy as np
import pytest
from omega.geometry import _assemble
from theta.flow import _vjp
from theta.plaquette_v2 import destination


@pytest.mark.parametrize("n,m",[(1,1),(4,16),(19,4),(600,16),(4097,16)])
def test_endpoints(device,n,m):
    o=device
    rng=np.random.default_rng(108+n)
    rows=np.array((0,n//2,n-1),np.int32)
    centers=rows[::-1].copy()
    cols=rng.integers(0,n,(n,m),dtype=np.int32)
    cols[:,0]=centers[0]
    if m>=4:
        cols[:,1:4]=centers[None]
    valid=(np.abs(np.arange(n)[None,:,None]-rows[:,None,None])<=1)
    keep=valid&(np.abs(cols[None]-centers[:,None,None])<=1)
    values=rng.random((3,n,m),dtype=np.float32)*keep
    values[2]=0
    a,c,k=(o.array(q,o.index) for q in (rows,centers,cols))
    x=o.array(values)
    g=o.array(rng.standard_normal((n,3),dtype=np.float32))
    def simple(v):
        return _assemble(o,v.moveaxis(0,-1).reshape(-1,3),k.reshape(-1),n)
    y,(dx,)=_vjp(o,lambda v:destination(o,v,k,a,c),[x],g)
    target,(expected,)=_vjp(o,simple,[x],g)
    assert np.array_equal(o.numpy(y).view(np.uint32),o.numpy(target).view(np.uint32))
    assert np.array_equal(o.numpy(dx),o.numpy(expected))
    assert np.array_equal(o.numpy(dx),o.numpy(g)[cols].transpose(2,0,1))

