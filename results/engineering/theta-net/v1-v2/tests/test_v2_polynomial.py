# (c) 2026 Vlad-Andrei Pomirleanu
"""Cross residual polynomials, smooth transitions and directional adjoints."""

from dataclasses import replace
import numpy as np
import pytest
from theta.config import Config
from theta.multigrid import cross_inverse,refine
from theta.flow import _vjp


def reference(m,d,degree,gate,ridge):
    """Solve and differentiate the normal equations in a host reference."""
    p=m.shape[-1]
    eye=np.eye(p)
    e=ridge*((m*m).sum()/p+.0001)
    edot=2.*ridge*(m*d).sum()/p
    a=m.T@m+e*eye
    z=np.linalg.solve(a,m.T)
    dz=np.linalg.solve(a,d.T-(m.T@d+d.T@m+edot*eye)@z)
    r=eye-m@z
    dr=-d@z-m@dz
    v,dv=z,dz
    for _ in range(degree.bit_length()-1):
        dv=dv+dv@r+v@dr
        v=v+v@r
        dr=dr@r+r@dr
        r=r@r
    norm=(r*r).sum()
    t=np.clip((gate-norm)/(.75*gate),0.,1.)
    s=t*t*(3.-2.*t)
    ds=-6.*t*(1.-t)*2.*(dr*r).sum()/(.75*gate)
    return z+s*(v-z),dz+ds*(v-z)+s*(dv-dz),s


@pytest.mark.parametrize("p,degree,gate",((4,4,.0625),(8,16,.25),(4,Config().local_refinement,Config().detail_gate),
                                        (8,Config().refinement,Config().global_gate)))
@pytest.mark.parametrize("kind",("full","singular","transition"))
def test_cross_response(device,p,degree,gate,kind):
    o=device
    rng=np.random.default_rng(744+p)
    cfg=replace(Config(),local_refinement=degree,refinement=degree,global_gate=gate,detail_gate=gate)
    m=np.eye(p,dtype="f")
    if kind=="singular":
        m[-1,-1]=0.
    if kind=="transition":
        # Select a small singular value that puts one residual in the middle of the transition.
        r=(gate*.625)**(1./(2*degree))
        a=cfg.ridge*(1./r-1.)/p
        m[-1,-1]=np.sqrt(a*(p-1+p*1.e-4)/(1.-a))
    d=rng.standard_normal(m.shape,dtype="f")
    g=rng.standard_normal(m.shape,dtype="f")
    v,dv,s=reference(m.astype("d"),d.astype("d"),degree,gate,cfg.ridge)
    if kind=="transition":
        assert .05<s<.95
    else:
        assert s==float(kind=="full")
    y,(h,)=_vjp(o,lambda q:cross_inverse(o,q,cfg),[o.array(m[None])],o.array(g[None]))
    o.finite(y,h)
    assert np.allclose(o.numpy(y)[0],v,atol=2.e-6,rtol=2.e-6)
    direction=(o.numpy(h)[0].astype("d")*d).sum()
    assert abs(direction-(dv*g).sum()) < 2.e-5*max(1.,np.linalg.norm(dv)*np.linalg.norm(g))


def test_degree_guard(device):
    u=device.eye(4)
    for k,g in ((1,.25),(5,.1),(16,.3),(16,0.)):
        with pytest.raises(ValueError):
            refine(device,u,u,k,g)

