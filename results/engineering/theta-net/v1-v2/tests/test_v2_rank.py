# (c) 2026 Vlad-Andrei Pomirleanu
"""Rank witnesses and deterministic pivot projections."""

from dataclasses import replace
from fractions import Fraction
import numpy as np
import pytest
from theta.config import Config
from theta.model import preprocess
from theta.sheaf import support
from theta.flow import _vjp
from theta.multigrid import points
from two_scale import reduce_fp32, determinant4, triangle_rank
from words import planted


def test_binary_reduction():
    prime = 65521
    x = np.asarray([0.,-0.,.125,-.7,1.,np.finfo("f").tiny,np.finfo("f").max,
                    np.finfo("f").smallest_subnormal,-np.finfo("f").smallest_subnormal],"f")
    values = [Fraction(float(t)) for t in x]
    exact = [v.numerator*pow(v.denominator,-1,prime)%prime for v in values]
    assert np.array_equal(reduce_fp32(x,prime),exact)
    with pytest.raises(ValueError):
        reduce_fp32(np.asarray([np.inf],"f"),prime)
    with pytest.raises(ValueError):
        reduce_fp32(x,32)


def test_determinant_witness():
    prime = 65521
    a = np.eye(4,dtype=np.int64)
    b = a[[2,1,0,3]]
    c = a[[0,0,2,3]]
    m = np.asarray([[4,-3,1,8],[6,5,-2,7],[9,0,3,-2],[7,4,0,1]],dtype=np.int64)
    entries = np.stack((a,b,c,prime*a,m))
    actual = determinant4(entries,prime)
    assert np.array_equal(actual,[1,prime-1,0,0,round(np.linalg.det(m))%prime])
    x = np.zeros((64,8,4),"f")
    sites = np.arange(4).reshape(1,-1)
    nbr = np.full((64,4),-1)
    assert triangle_rank(x,x,sites,nbr)["nonzero"]==[0]*4
    x[:4] = a[:,None,:]
    assert triangle_rank(x,x,sites,nbr)["nonzero"]==[1]*4
    nbr[0,0]=4
    with pytest.raises(ValueError):
        triangle_rank(x,x,sites,nbr)


@pytest.mark.parametrize("local,exponent",[(False,0),(True,0),(False,-149),(True,-149)])
def test_pivot_adjoint(device,local,exponent):
    o = device
    rng = np.random.default_rng(216)
    n = 513
    ids = np.asarray([0,5,5,41,98,220,511,512],"i")
    if local:
        ids = np.minimum(64*np.arange(9)[:,None]+[0,4,11,45],n-1).astype("i")
    index = o.convert(ids)
    x = rng.standard_normal((n,7),dtype=np.float32)
    integers = rng.integers(-100000,100000,(ids.size,7),dtype=np.int32)
    xbar = np.zeros_like(x,dtype=np.int64)
    np.add.at(xbar,ids.ravel(),integers)
    g = np.ldexp(integers.astype("f"),exponent)
    ref = np.ldexp(xbar.astype("f"),exponent)
    y,(dx,) = _vjp(o,lambda z:points(o,z,index),[o.array(x)],o.array(g))
    assert np.array_equal(o.numpy(y),x[ids.ravel()])
    assert np.array_equal(o.numpy(dx).view("u4"),ref.view("u4"))


@pytest.mark.parametrize("p",(6,8))
def test_paired_cross_adjoints(device,p):
    o,n = device,513
    cfg = replace(Config(),pivots=p)
    s = support(o,preprocess(o,planted(n),"R1",cfg))
    rng = np.random.default_rng(552)
    x = o.array(rng.standard_normal((n,16,16),dtype="f"))
    def pack(q):
        return o.cat([v.reshape(n,-1) for v in q])
    def actual(z):
        if o.device=="metal":
            from theta.metal_v2 import cross_fields
            return pack(cross_fields(z,s))
        a = o.cat((z[:,:,:4],z[:,:,8:12]))
        b = o.cat((z[:,:,4:8],z[:,:,12:16]))
        return pack([a[:,:p].swapaxes(1,2),b[:,:p].swapaxes(1,2),a[:,p:p+4].swapaxes(1,2),
                     b[:,p:p+4].swapaxes(1,2),a[:,p+4:]])
    g = o.array(rng.standard_normal((n,8*(16+p+4)),dtype="f"))
    y,(dy,) = _vjp(o,actual,[x],g)
    # Flatten the independent storage map once for a direct gather and its transpose.
    r = np.arange(256).reshape(16,2,2,4).transpose(2,1,3,0).reshape(2,8,16)
    ids = np.r_[r[0,:,:p].ravel(),r[1,:,:p].ravel(),
                r[0,:,p:p+4].ravel(),r[1,:,p:p+4].ravel(),r[0,:,p+4:].T.ravel()]
    ref = np.zeros((n,256),"f")
    ref[:,ids] = o.numpy(g)
    assert np.array_equal(o.numpy(y),o.numpy(x).reshape(n,-1)[:,ids])
    assert np.array_equal(o.numpy(dy).reshape(n,-1),ref)

@pytest.mark.parametrize("cut", [0,5,52])
def test_local_interior_submatrix(cut):
    """Compare restricted triangle spectra with a fully materialized small operator."""
    from two_scale import interior_rank
    n = 192
    gen = np.random.default_rng(140)
    x,y = gen.standard_normal((2,n,8,4),dtype="f")
    residual = gen.standard_normal((n,3,8),dtype="f")
    sites = np.arange(n)
    nbr = np.stack((sites,sites^8,sites^32),1)
    nbr[sites%64<cut,1] = (sites[sites%64<cut]+64)%n
    nbr[sites%64==31,2] = -1
    k = min(16,64-cut)
    keep = (np.arange(0,n,64)[:,None]+np.arange(cut,cut+k)).ravel()
    local = sites[:,None]//64==sites[None,:]//64
    report = interior_rank(x,y,residual,nbr)
    assert report["minimum_sites"]==64-cut
    assert report["kept"]==len(keep)
    i,j = np.nonzero(nbr>=0)
    for h in range(4):
        fields = []
        for a in (h,h+4):
            mat = local*(x[:,a]@y[:,a].T)
            mat[i,nbr[i,j]] += residual[i,j,a]
            fields.append(mat[keep])
        u,v = fields
        s = np.linalg.svd(u@v.T,compute_uv=False)
        assert np.isclose(1.e-5*s[0],report["cutoffs"][h],rtol=2.e-5,atol=0.)
        assert int((s>1.e-5*s[0]).sum())==report["counts"][h]
    assert report["lower"]==min(report["counts"])-16



@pytest.mark.parametrize("power",(-79,-76,-66,-44,-13,-12,0,20))
def test_rescaled_derivative(device,power):
    from theta.multigrid import field_ratio
    o=device
    d=np.ldexp(np.array([1.,1.5,1.75],"f"),power)
    n=d*np.array([1.,-.75,2.],"f")
    seed=np.array([.5,1.,-.5],"f")
    y,(dn,dd)=_vjp(o,lambda a,b:field_ratio(o,a,b),
                   [o.array(n),o.array(d)],o.array(seed))
    o.finite(y,dn,dd)
    assert np.array_equal(o.numpy(y),n/d)
    assert np.allclose(o.numpy(dn),seed/d,rtol=3.e-7,atol=0.)
    assert np.allclose(o.numpy(dd),-seed*(n/d)/d,rtol=3.e-7,atol=0.)


@pytest.mark.parametrize("power",(-33,-21,-10,0))
def test_small_restricted_direction(device,power):
    from theta.multigrid import fit_scales
    o=device
    g=np.array([[1.,-1.],[1.,-1.]],"f")[...,None]
    l=np.ldexp(np.array([[1.,1.],[-1.,-1.]],"f"),power)[...,None]
    h=np.array([[4.,0.],[-3.,2.]],"f")[...,None]
    valid=o.convert(np.ones((2,2),bool))
    a,b,r=fit_scales(o,*map(o.array,(g,l,h)),valid)
    a,b,r=map(o.numpy,(a,b,r))
    assert np.max(abs(a*g+b*l+r-h))<1.e-6
    assert abs((g*r).sum())<1.e-6
    if power<-16:
        assert b.item()==0.
    else:
        assert abs((l*r).sum())<1.e-6
        assert abs(b.item()*2.**power-1.25)<1.e-6

