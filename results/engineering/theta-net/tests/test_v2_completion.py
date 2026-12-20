# (c) 2026 Vlad-Andrei Pomirleanu
"""Conservative completion of a planar backbone with two-rung termini."""

from dataclasses import replace
import numpy as np
import pytest
from theta.partition import inside
from theta.teichmuller import augment, decorate_and_weld
from theta.config import Config
from theta.ribbon import decompose


def trial(x,setting):
    cfg=replace(Config(),short_completion=setting,medium_completion=setting)
    p=inside(x)
    g=decompose(p.mates)
    fixed=decorate_and_weld(g,x,cfg)
    v,h,preferred=augment(p,g,x,cfg)
    geometry=decorate_and_weld(h,x,cfg,preferred)
    assert h.genus==g.genus==0
    assert np.array_equal(v.p,p.p) and np.array_equal(v.open,p.open)
    assert v.log_z==p.log_z and v.log_mode==p.log_mode
    paired=p.mates>=0
    assert np.array_equal(v.mates[paired],p.mates[paired])
    filled=v.mates>=0
    assert np.array_equal(v.mates[v.mates[filled]],np.flatnonzero(filled))
    old=[q.opposite for q in fixed.seams]
    new=[q.opposite for q in geometry.seams]
    assert new[:len(old)]==old and len(set(new))==len(new)
    assert len(geometry.cylinders)+len(new)==len(h.stacks)
    assert all(abs(q.opposite[1]-q.opposite[0])>=12 and 1<=q.gap<=2 for q in geometry.seams)
    return len(new)-len(old),len(v.pairs)-len(p.pairs)


@pytest.mark.parametrize("n",(53,85,86,124,300,301,512))
def test_completion_preserves_support(n):
    rng=np.random.default_rng(42+n)
    for _ in range(3):
        x=rng.integers(0,4,n,dtype=np.int32)
        trial(x,(.88,5.,.12,.15))
        assert trial(x,(.88,5.,1.,1.))==(0,0)


@pytest.mark.parametrize("n",(85,86,513,1000))
def test_completion_disabled(n):
    x=np.arange(n,dtype=np.int32)%4
    p=inside(x)
    g=decompose(p.mates)
    cfg=replace(Config(),short_completion=(.88,5.,0.),medium_completion=(.88,5.,0.))
    cases=[replace(cfg,coaxial=False),replace(cfg,short_completion=(),medium_completion=())]
    if n>512:
        cases.append(cfg)
    for current in cases:
        q,h,preferred=augment(p,g,x,current)
        assert q is p and h is g and preferred is None


def test_recruited_rungs():
    rng=np.random.default_rng(576)
    for _ in range(120):
        x=rng.integers(0,4,91,dtype=np.int32)
        new,delta=trial(x,(.88,5.,.10,.15))
        if new and delta:
            assert (new,delta)==trial(x,(.88,5.,.10,.15))
            return
    raise AssertionError("No compatible additional rung")

