# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent derivatives for the canonical slot representation."""

import numpy as np
import pytest
from dataclasses import replace
from theta.config import Config
from theta.model import preprocess
from theta.flow import _vjp
from theta.sheaf import support
from theta.streaming import (canonical_transpose,canonical_attention,pack_slots,separate,
                             transpose_packed,grid,mask_pairs)
from words import planted
from certify_v2 import error


@pytest.mark.parametrize("p,l",[(8,4),(8,0),(6,4),(6,0)])
def test_paired_permutation(device,p,l):
    o = device
    n = 513
    cfg = replace(Config(),pivots=p,local_pivots=l)
    b = preprocess(o,planted(n),"R1",cfg)
    s = support(o,b)
    rng = np.random.default_rng(2027+p+l)
    x,g = (o.array(rng.standard_normal((n,8,64),dtype=np.float32)) for _ in range(2))
    t = lambda v: canonical_transpose(o,v,s)
    def reference(v):
        a = o.numpy(separate(o,v))
        w = p+l
        a = np.concatenate((np.concatenate((a[:,:w,16:],a[:,:w,:16]),-1),
                            a[:,w:].reshape(-1,32)[o.numpy(s.reverse)].reshape(n,16-w,32)),1)
        return np.concatenate((a[:,:8],a[:,8:]),-1)
    y,(dx,) = _vjp(o,t,[x],g)
    assert np.array_equal(o.numpy(y),reference(x))
    assert np.array_equal(o.numpy(dx),reference(g))
    assert np.array_equal(o.numpy(t(y)),o.numpy(x))
    assert np.array_equal(o.numpy(pack_slots(o,separate(o,x))),o.numpy(x))
    slot = o.numpy(separate(o,mask_pairs(o,x,b["valid"])))
    assert not np.any(slot[~o.numpy(b["valid"])])


@pytest.mark.parametrize("n,keep",[(1,.0),(5,.1),(17,.5),(93,1.)])
def test_paired_attention(device,n,keep):
    o = device
    rng = np.random.default_rng(19+n)
    q = o.array(rng.standard_normal((n,8,224),dtype=np.float32))
    valid = o.array(rng.random((n,16))<keep)
    def columns(y,z):
        return o.cat((y.reshape(n,-1),z.reshape(n,-1)))
    def eval1(x):
        return columns(*canonical_attention(o,x,valid))
    def eval2(x):
        h = x[...,32:].reshape(n,8,3,2,2,16)
        output=[]
        for i in range(2):
            u,v,w = (h[:,:,j,i].swapaxes(1,2) for j in range(3))
            keep = valid[:,8*i:8*(i+1)]
            score = (u@v.swapaxes(-1,-2))*.25 + o.xp.where(keep[:,None,None],0.,-1.e6)
            val = o.softmax(score,-1)@w
            output.append(val.swapaxes(1,2).reshape(n,8,32)*o.float(keep)[:,:,None])
        return columns(o.cat(output),o.xp.tanh(o.cat((x[...,:16],x[...,16:32]),1)))
    g = o.array(rng.standard_normal((n,8*64+16*16),dtype=np.float32))
    x,(a,) = _vjp(o,eval1,[q],g)
    y,(b,) = _vjp(o,eval2,[q],g)
    assert error(o.numpy(y),o.numpy(x)) < 1.e-6
    assert error(o.numpy(b),o.numpy(a)) < 1.e-6


@pytest.mark.parametrize("n",(1,257,16385))
def test_paired_grid(device,n):
    x = np.zeros((n,8,64),dtype=np.float32)
    x[0,1,7] = np.finfo("f").tiny
    x[-1,7,63] = -np.finfo("f").max
    x[n//2,6,30] = 4.
    e = grid(device,device.array(x),Config())
    assert tuple(int(k.item()) for k in e)==(3,128)
