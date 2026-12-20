# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent evaluation of integer bounds on small dense fixtures."""

from copy import deepcopy
import ctypes as ct
from math import isqrt
import numpy as np
import pytest
import product_bound as bound


@pytest.mark.parametrize("n",(4,12,64,96))
def test_exact_signed_products(n):
    rng=np.random.default_rng(n)
    a,b=[rng.integers(-(1<<25),1<<25,(n,n),dtype=np.int64) for _ in range(2)]
    a[:2,:]=1<<25
    a[1]*=-1
    b[0,:]=1<<25
    assert np.array_equal(bound.product(a,b),a @ b.T)
    with pytest.raises(ValueError):
        bound.product(a+1,b)


def test_largest_integer_dot():
    from theta.fast_prep import library
    fn=library().product_witness_v2
    fn.argtypes=[ct.c_int]+[ct.c_void_p]*3
    fn.restype=ct.c_int
    n=64
    a=np.full((n,n),1<<25,np.int32)
    b=a.copy()
    b[0,:]*=-1
    z=np.empty((n,n),np.int64)
    assert fn(n,a.ctypes.data,b.ctypes.data,z.ctypes.data)==0
    assert np.all(z[:,0]==-(n<<50)) and np.all(z[:,1:]==n<<50)
    b[2,0]+=1
    assert fn(n,a.ctypes.data,b.ctypes.data,z.ctypes.data)==2


@pytest.mark.parametrize("local",(False,True))
def test_real_enclosure(local):
    # All generated values in this independent check are exact multiples of 2^-24.
    # Python integers preserve the products without a floating reference.
    n=64
    rng=np.random.default_rng(42+local)
    def draw(k):
        return np.ldexp(rng.integers(-2**23,2**23,(n,k),dtype=np.int32).astype("f"),-24)
    def unit(v):
        return np.ldexp(v,24).astype(np.int64).astype(object)
    a,b=draw(n),draw(n)
    oracle=bound.start([a,b])
    for key in ("flat","two_level"):
        real,terms,host=[],[],[]
        for _ in range(2):
            u,v,x,y,r=map(draw,(8,8,4,4,n))
            level=(key=="two_level")
            terms.append(bound.represented(u,v,x if level else None,y if level else None,r))
            c=unit(u) @ unit(v).T+(unit(r)<<24)
            if level:
                c+=unit(x) @ unit(y).T
            real.append(c)
            raw=u @ v.T+r
            if level:
                raw+=x @ y.T
            host.append(raw)
        output=host[0] @ host[1].T
        bound.add(oracle,key,terms,output)
        if (key=="two_level")==local:
            truth=(unit(a) @ unit(b).T)<<48
            errors=dict(factor=real[0] @ real[1].T-truth,computed=(unit(output)<<72)-truth)
    evidence=bound.finish(oracle)
    for k,m in errors.items():
        lo,hi=evidence["intervals"][k]["two_level" if local else "flat"]
        sq=sum(v*v for v in m.ravel())
        assert (lo<<60)**2<=sq<=(hi<<60)**2
    bad=deepcopy(evidence)
    bad["target"]=0
    with pytest.raises(ValueError):
        bound.enclose(bad)
    assert isqrt(bound.squared(np.full((4,4),2**26,np.int64)))==1<<28

