# (c) 2026 Vlad-Andrei Pomirleanu
"""Geometric response, covariance transport and input-only descriptor checks."""

from dataclasses import replace
import numpy as np
import pytest
from theta.config import Config
from theta.covalent import response
from theta.priors import prepare_stress
from theta.holonomy import propose
from theta.model import prepare
from theta.contact_prior import augmented
from response_r2 import features
from words import planted
from contact_control import count_masses


def frame():
    n=21
    rng=np.random.default_rng(952)
    x=rng.standard_normal((n,3),dtype="f")
    x-=x.mean(0)
    k=np.arange(n)
    b=(abs(k[:,None]-k)==1).astype("f")
    h=(k[:,None]%3==1).astype("f")
    d=np.linalg.norm(x[:,None]-x[None],axis=-1)*1.13
    return x,b,h,d


def test_response_inference(device):
    x,b,h,d=frame()
    actual=device.numpy(response(device,*map(device.array,(x,b,h,d))))
    ref=features(x,b,h,d)[...,:16]
    assert np.max(abs(actual-ref))<1.e-6
    assert np.max(abs(actual.mean(0)))<2.e-6


@pytest.mark.parametrize("reflect",(False,True))
def test_response_equivariance(device,reflect):
    x,b,h,d=frame()
    q=np.asarray([[0.,1.,0.],[-1.,0.,0.],[0.,0.,(-1. if reflect else 1.)]],"f")
    def compute(z):
        return device.numpy(response(device,*map(device.array,(z,b,h,d))))
    val=compute(x)
    assert np.max(abs(compute(x@q)-np.einsum("nik,ij->njk",val,q)))<2.e-6


def test_metric_relaxation():
    x,b,h,d=frame()
    cfg=replace(Config(),stress_start=1)
    y=prepare_stress(d,x[None],cfg)[0]
    assert np.max(abs(y-1.13*x))<4.e-6
    assert np.array_equal(prepare_stress(d,x,replace(cfg,stress_start=0)),x)


def test_input_mass_normalization():
    x=np.arange(128)%4
    def entry(a):
        return dict(entries=[dict(feats=np.eye(4)[a])])
    w=count_masses([entry(x),entry(x),entry((x+1)%4)])
    assert np.isclose(w.mean(),1.) and w[0]==w[1] and 1.99<w[2]/w[1]<=2.


@pytest.mark.parametrize("n",(53,97,301))
def test_flank_descriptors(n):
    cfg=Config()
    e=dict(feats=planted(301)['feats'][:n].copy(),N=n)
    v=propose(e["feats"][:,:4].argmax(1),cfg)
    b=prepare(e,"R1",cfg)
    i,j=np.nonzero(np.triu(b["active"],12))
    z,cuts=augmented(v,b["initial"],b["other"],i,j)
    assert z.shape==(len(i),903) and cuts[-1]==315
    assert z.dtype==np.float32 and np.isfinite(z).all()
    assert np.all(np.isfinite(b["intensity"]))


def radial_example():
    x,b,h,d=frame()
    rng=np.random.default_rng(1326)
    step=np.arange(len(x))
    gap=np.abs(step[:,None]-step)
    local=np.where(b>0,1.,np.where(gap==3,.72,np.where(gap%3==0,.24,0.)))
    base=dict(initial=rng.normal(size=x.shape).astype("f"),bond=b>0,prior=d*.86,local=local.astype("f"))
    fields=dict(d0=d,confidence=1.+np.sin(d)*.5,elastic=.5+.3*np.cos(d),P=1./(1.+d))
    return 3.*x,base,fields


def test_radial_training_design(device):
    from theta.contour_a import radial_field
    from strain_graph import features as target
    o=device
    x,b,out=radial_example()
    cfg=Config()
    ref=target(x,b,out,cfg)
    expected=ref["h"]@np.asarray(cfg.radial_rule,"f")
    mass=(np.exp(-(ref["r"]/cfg.axis_length)**2)+4.*b["bond"].astype("f")).sum(1)
    result=radial_field(o,o.convert(b),o.array(ref["x"]),o.array(ref["delta"]),
                        o.array(ref["r"]),o.array(mass),o.convert(out),cfg.radial_rule)
    assert np.max(abs(o.numpy(result)-expected))<6.e-6
    assert np.array_equal(o.numpy(result),o.numpy(result).T)


@pytest.mark.parametrize("reflect",(False,True))
def test_radial_isometry(device,reflect):
    from theta.contour_a import filter_axes
    o=device
    x,b,out=radial_example()
    q=np.asarray([[0.,1.,0.],[-1.,0.,0.],[0.,0.,(-1. if reflect else 1.)]],"f")
    def compute(z):
        return o.numpy(filter_axes(o,o.convert(b),o.array(z),Config(),o.convert(out)))
    assert np.max(abs(compute(x@q)-compute(x)@q))<8.e-6



@pytest.mark.parametrize("strength",(.0,.6,1.25))
def test_cylinder_separation(device,strength):
    from theta.contour import translated
    rng=np.random.default_rng(945)
    x=rng.normal(size=(4,16,3)).astype("f")
    ids=np.array([0,1,1,2,2,3,4,0,1,1,2,2,3,4,5,6])
    project=np.equal.outer(ids,ids).astype("f")
    project/=project.sum(1)[:,None]
    q=np.asarray([[0.,1.,0.],[-1.,0.,0.],[0.,0.,-1.]],"f")
    def move(z):
        return device.numpy(translated(device.array(z),device.array(project),.8,strength))
    adjust=move(x)
    change=adjust-x
    assert np.max(abs((change[:,:,None]-change[:,None])[:,project>0]))<8.e-7
    shift=np.asarray([.25,-2.,.75],"f")
    assert np.max(abs(move(x@q+shift)-(adjust@q+shift)))<2.e-6
    assert np.max(abs(adjust.mean(1)-x.mean(1)))<1.e-6


def test_cylinder_sheet_independence(device):
    from theta.contour import translated
    x=np.arange(4*17*3,dtype="f").reshape(4,17,3)%13.-3.
    p=np.eye(17,dtype="f")
    def move(z):
        return device.numpy(translated(device.array(z),device.array(p),.85,.75))
    fitted=move(x)
    x[1]+=x[3]*.28
    changed=move(x)
    assert np.array_equal(changed[[0,2,3]],fitted[[0,2,3]])
    assert np.max(abs(changed[1]-fitted[1]))>1.

