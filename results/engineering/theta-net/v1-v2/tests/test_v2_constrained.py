# (c) 2026 Vlad-Andrei Pomirleanu
"""Orthogonality and derivative checks for the constrained local fit."""

import numpy as np
import pytest
from theta.config import Config
from theta.multigrid import preserve,fit_scales,equalize
from theta.flow import _vjp


def stencil(o,case):
    # Mutually orthogonal directions on the observation support.
    s=np.eye(16,dtype="f")
    g=s[0]+s[2]
    l=s[1]+.125*s[0]
    q=s[0]+.5*s[3]
    if case=="null":
        q*=0.
    if case=="unrelated":
        q=s[5]
    if case=="parallel":
        q=l.copy()
    d=g+1.25*l+.07*q+.18*s[6]
    if case=="large":
        d+=g
    if case=="zero":
        g*=0.
        l*=0.
        d*=0.
    x=[o.array(v.reshape(8,2,1)) for v in (g,l,q,d)]
    return (*x,o.array(np.ones((8,2),bool)))


@pytest.mark.parametrize("case",("null","unrelated","parallel","large","zero","regular"))
def test_local_constraint(device,case):
    o=device
    g,l,q,d,m=stencil(o,case)
    ref=fit_scales(o,g,l,d,m)
    a,b,c,r=preserve(o,g,l,q,d,m,ref,.25)
    o.finite(a,b,c,r)
    z=a*g
    w=b*l+c*q
    assert np.max(abs(o.numpy(z+w+r-d)))<5.e-7
    assert abs(float((z*r).sum().item()))<5.e-7
    assert abs(float((w*r).sum().item()))<5.e-7
    if case=="regular":
        # The second direction has support on the observed global field.
        assert float(a.item())==1.
        assert abs(float(c.item())-.07)<2.e-6
        assert abs(float(b.item())-1.25)<2.e-6
    else:
        assert float(c.item())==0.
        for u,v in zip((a,b,r),ref):
            assert np.array_equal(o.numpy(u),o.numpy(v))


def test_active_adjoint(device):
    o=device
    g,l,q,d,m=stencil(o,"regular")
    def residual(t):
        result=preserve(o,g,l,q,t,m,fit_scales(o,g,l,t,m),.25)
        return result[-1]
    # The residual variation is the projection along q and l onto the
    # intersection of the two tangent constraints.
    y,(h,)=_vjp(o,residual,[d],q)
    o.finite(y,h)
    gv,lv,qv=[o.numpy(v).reshape(-1).astype("d") for v in (g,l,q)]
    w=1.25*lv+.07*qv
    basis=np.stack((lv,qv),1)
    rows=np.stack((gv,w))
    j=np.eye(len(w))-basis@np.linalg.solve(rows@basis,rows)
    assert np.allclose(j.T@qv,o.numpy(h).reshape(-1),atol=2.e-6,rtol=0.)


@pytest.mark.parametrize("n",(1,49,64,65,191))
def test_leaf_change_of_basis(device,n):
    o=device
    cfg=Config()
    rng=np.random.default_rng(n)
    t=rng.standard_normal((n,4,4),dtype="f")
    t[:,1]*=0.
    a=o.numpy(equalize(o,o.array(t),cfg))
    for start in range(0,n,64):
        for c in range(4):
            q=t[start:start+64,c].astype("d")
            u,s,v=np.linalg.svd(q,full_matrices=False)
            growth=1.+cfg.leaf_boost*(1.-cfg.leaf_gain*s*s/(sum(s*s)+cfg.leaf_trace))**(2**cfg.leaf_squares)
            target=(u*(s*growth))@v
            assert np.all(growth>=1.) and np.all(growth<=1.+cfg.leaf_boost)
            error=np.linalg.norm(target-a[start:start+64,c])
            assert error<1.e-5*max(1.,np.linalg.norm(target))
    assert np.array_equal(t[:,1],a[:,1])

