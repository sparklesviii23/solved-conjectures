# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent D spectral design, frame invariants and finite-state controls."""

from dataclasses import replace
import numpy as np
from scipy.spatial.distance import cdist
import pytest
from theta.config import Config
from theta.priors import observation_metric,spectral_columns
from theta.model import stress_projection
from theta.flow import _vjp
from local_trial import rate


@pytest.mark.parametrize("n",(64,128))
def test_spectral_design(n):
    s=np.linspace(.075,23.,10)
    r=spectral_columns(n,s)
    for i,x in enumerate((s-.09)*10./n-1.):
        h=n/(n+208.)
        c=((s-.09)*10./n-1.).mean()
        z=x-c
        row=[1.,x,h*x,c,h*c,h,2.*i/9.-1.,(2.*i/9.-1.)*h,z*z,z*z*h,x*x,x*x*h]
        assert np.allclose(row,r[i],atol=1.e-14,rtol=1.e-14)


@pytest.mark.parametrize("n",(32,64,128))
def test_spectral_invariants(n):
    rng=np.random.default_rng(945)
    modes=rng.normal(size=(n,64,4)).astype("f")*.14
    d,x=observation_metric(modes,Config().spectral_rule)
    signs=(2*rng.integers(2,size=(64,4))-1).astype("f")
    e,y=observation_metric(modes*signs,Config().spectral_rule)
    assert np.array_equal(d,d.T) and np.all(d.diagonal()==0.)
    assert np.allclose(d,e,rtol=2.e-10,atol=2.e-10)
    assert np.max(abs(x.mean(1)))<1.e-12
    for a,b in zip(x,y,strict=True):
        assert np.max(abs(cdist(a,a)-cdist(b,b)))<1.e-8
    q=d**2
    q-=q.mean(0)
    q-=q.mean(1,keepdims=True)
    assert np.linalg.matrix_rank(q,tol=1.e-8)<=10


def test_identical_frame_tie(device):
    o=device
    rng=np.random.default_rng(835)
    x=rng.normal(size=(16,3)).astype("f")
    d=cdist(x,x).astype("f")
    points=o.array(np.stack([x,-x,-x,x]))
    val,energy,sheets=stress_projection(o,points,o.array(d),o.array(d),4)
    assert np.all(np.diff(o.numpy(energy))>0.)
    assert np.array_equal(o.numpy(val),o.numpy(sheets)[0])


def test_common_mode_angular_gradient(device):
    o=device
    rng=np.random.default_rng(880)
    x=rng.normal(size=(4,16,3)).astype("f")
    d=cdist(x[0],x[0]).astype("f")
    def predict(z):
        return stress_projection(o,z,o.array(d),o.array(d),4)[0]
    value,(g,)=_vjp(o,predict,[o.array(x)],o.array(rng.standard_normal((16,3),dtype="f")))
    o.finite(value,g)
    assert np.max(abs(o.numpy(g).sum(1)))<1.e-5


@pytest.mark.parametrize("task",("A","D","R1","Scratch","R2"))
def test_decay_clock(task):
    s=dict(peak_rate=.001,warmup_steps=100,final_fraction=.05,
           relax_A=.016,tail_A=.0015,peak_D=.0002,relax_D=.06,tail_D=.015)
    clock=[rate(110,t,10000,s,task) for t in range(0,10001,100)]
    assert np.isclose(clock[0],.0002 if task=="D" else .001)
    assert min(clock)>0 and max(np.diff(clock))<0
    if task not in ("D","A"):
        assert np.isclose(clock[-1],.00005)

