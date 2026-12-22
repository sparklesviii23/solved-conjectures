# (c) 2026 Vlad-Andrei Pomirleanu
"""Dyadic enclosures for dense products of stored FP32 factors."""

import ctypes as ct
from math import isqrt
import numpy as np

P, K, R = 22, 18, 12
DIV = 1 << (2*P-K)
SCALE = 1 << (2*K-R)


def check(ok):
    if not ok:
        raise ValueError("Invalid integer product enclosure")


def ceiling(q):
    return isqrt(q-1)+1 if q else 0


def integer(a,power,limit):
    x=np.asarray(a)
    check(x.dtype==np.float32 and np.isfinite(x).all())
    q=np.rint(np.ldexp(x,power))
    check((np.abs(q)<=limit).all())
    return q.astype(np.int64)


def squared(a):
    # Bound each row separately. Add the row sums as arbitrary precision integers.
    n,m=a.shape
    check(a.dtype==np.int64 and 0<n<=2048 and 0<m<=2048)
    maximum=max(abs(int(a.min())),abs(int(a.max())))
    check(m*maximum**2<1<<63)
    return sum(map(int,np.sum(a*a,axis=1,dtype=np.int64)))


def product(a,b):
    from theta.fast_prep import library
    n=len(a)
    check(a.shape==b.shape==(n,n) and 4<=n<=2048 and n%4==0)
    check(a.dtype==b.dtype==np.int64)
    check(all(-(1<<25)<=x.min()<=x.max()<=1<<25 for x in (a,b)))
    a,b=[np.ascontiguousarray(t,dtype=np.int32) for t in (a,b)]
    out=np.empty((n,n),np.int64)
    fn=library().product_witness_v2
    fn.argtypes=[ct.c_int]+[ct.c_void_p]*3
    fn.restype=ct.c_int
    check(fn(n,a.ctypes.data,b.ctypes.data,out.ctypes.data)==0)
    return out


def represented(u,v,x,y,residual):
    n=len(u)
    check(n%64==0 and u.shape==v.shape==(n,8) and residual.shape==(n,n))
    a,b=(integer(t,P,1<<29) for t in (u,v))
    m=a @ b.T
    squares=[[squared(a),squared(b)]]
    if x is not None:
        check(x.shape==y.shape==(n,4))
        a,b=(integer(t,P,1<<29) for t in (x,y))
        for start in range(0,n,64):
            cut=slice(start,start+64)
            m[cut,cut]+=a[cut] @ b[cut].T
        squares.append([squared(a),squared(b)])
    m >>= 2*P-K
    m += integer(residual,K,1<<25)
    return m,dict(norm=squared(m),cross=squares)


def start(inputs):
    a,b=[integer(t,K,1<<25) for t in inputs]
    truth=product(a,b)
    return truth,dict(order=len(a),powers=[P,K,R],inputs=[squared(a),squared(b)],
                      target=squared(truth>>(2*K-R)),models={})


def add(oracle,name,terms,actual):
    truth,record=oracle
    (a,c),(b,d)=terms
    x=product(a,b)
    # The first enclosure tests the exact real product of the stored factors.
    # The second uses the dense FP32 output without a bound on a floating dot.
    error=(x-truth)>>(2*K-R)
    computed=integer(actual,R,1<<30)-(truth>>(2*K-R))
    record["models"][name]=dict(rows=[c,d],factor=squared(error),computed=squared(computed))


def radius(row,n,local):
    check(set(row)=={"norm","cross"} and len(row["cross"])==1+int(local))
    check(type(row["norm"]) is int and 0<row["norm"]<=n*n*(1<<50))
    # Floor from precision 2P to K and round the active residual once.
    error=3*n//2
    for k,pair in zip([8,4] if local else [8],row["cross"],strict=True):
        check(len(pair)==2 and all(type(z) is int and 0<=z<=k*n*(1<<58) for z in pair))
        delta=(ceiling(n*k)+1)//2
        e=delta*(sum(map(ceiling,pair))+delta)
        error+=(e+DIV-1)//DIV
    return ceiling(row["norm"]),error


def margin(terms):
    (a,x),(b,y)=terms
    return x*b+y*a+x*y


def enclose(w):
    n=w["order"]
    check(type(n) is int and 64<=n<=2048 and n%64==0 and w["powers"]==[P,K,R])
    check(len(w["inputs"])==2 and all(type(z) is int and 0<z<=n*n*(1<<50) for z in w["inputs"]))
    ref=margin([(ceiling(z),n//2) for z in w["inputs"]])
    check(type(w["target"]) is int and 0<w["target"]<n*(1<<63))
    check(isqrt(w["target"])*SCALE>ref+n*SCALE)
    primary,observed={},{}
    check(set(w["models"])=={"flat","two_level"})
    for key,m in w["models"].items():
        check(set(m)=={"rows","factor","computed"} and len(m["rows"])==2)
        r=margin([radius(t,n,key=="two_level") for t in m["rows"]])
        for kind,bounds,allowance in (("factor",primary,ref+r+n*SCALE),
                                      ("computed",observed,ref+3*n*SCALE//2)):
            value=m[kind]
            check(type(value) is int and 0<=value<n*(1<<63))
            lo=max(0,isqrt(value)*SCALE-allowance)
            hi=ceiling(value)*SCALE+allowance
            bounds[key]=[lo,hi]
    for group in (primary,observed):
        group["lower_milli"]=1000*group["flat"][0]//group["two_level"][1]
    return dict(factor=primary,computed=observed)


def validate(w):
    check(set(w)=={"order","powers","inputs","target","models","intervals"} and w["order"]==2048)
    bounds=enclose(w)
    check(w["intervals"]==bounds and all(c["two_level"][0]>0 for c in bounds.values()))
    check(min(c["lower_milli"] for c in bounds.values())>=2500)
    return True


def finish(oracle):
    w=oracle[1]
    return dict(w,intervals=enclose(w))


def replay(local):
    import fcntl
    from omega.runtime import setup
    from two_scale import evaluate
    from pivot_sensitivity import equal_budget
    count=0
    check(set(local)=={"metal","mlx","cpu"})
    with open(".cache/device.lock","a+") as guard:
        fcntl.flock(guard,fcntl.LOCK_EX|fcntl.LOCK_NB)
        for tag in ("cpu","mlx","metal"):
            o=setup(tag)
            if not o.is_torch:
                o.xp.set_cache_limit(250000000)
            for record in local[tag]["v2"]["hierarchy"]:
                observed=evaluate(o,record["seed"],certificate=True)
                check(observed["enclosure"]==record["enclosure"])
                validate(observed["enclosure"])
                count+=1
            for record in local[tag]["v2"]["matched"]:
                observed=equal_budget(o,record["seed"])
                check(observed["enclosure"]==record["enclosure"])
                check(observed["selection"]==record["selection"])
                validate(observed["enclosure"])
                count+=1
            if not o.is_torch:
                o.xp.clear_cache()
    return count

