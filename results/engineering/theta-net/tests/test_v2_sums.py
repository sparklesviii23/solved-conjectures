# (c) 2026 Vlad-Andrei Pomirleanu
"""Rounding controls for a long sequence of parameter adjoints."""

import numpy as np
import pytest
from theta.streaming import tile_sum


@pytest.mark.parametrize("steps",(64,256,512,1024))
def test_lost_increment(device,steps):
    o=device
    v=o.array(np.array([1.,-1.,2.,-2.],"f"))
    tiny=v*(2.**-25)
    old=(v,)
    correction=()
    naive=(v,)
    for _ in range(steps):
        old,correction=tile_sum(old,(tiny,),correction,True)
        naive,_=tile_sum(naive,(tiny,),(),False)
    want=o.numpy(v)*(1.+steps*2.**-25)
    assert np.array_equal(o.numpy(old[0]),want)
    assert np.array_equal(o.numpy(naive[0]),o.numpy(v))
    assert np.max(abs(o.numpy(correction[0])))==0.


def test_distinct_components(device):
    o=device
    rng=np.random.default_rng(42)
    terms=rng.standard_normal((512,10,5),dtype="f")
    acc=None
    correction=()
    for row in terms:
        acc,correction=tile_sum(acc,(o.array(row[:8]),o.array(row[8:])),correction,True)
    result=np.concatenate([o.numpy(t) for t in acc])
    exact=terms.sum(0,dtype="d")
    limit=3.*2.**-24*abs(terms).sum(0,dtype="d")
    assert np.all(abs(result-exact)<=limit)

