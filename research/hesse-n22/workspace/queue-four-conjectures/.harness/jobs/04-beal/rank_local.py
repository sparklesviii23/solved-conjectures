"""Local computation at 3 in (Z/9)[w,π], Φ5(w)=0, π²=−3(1+π)."""
import itertools
import json
from pathlib import Path
from harness_cache import cached_exact

Z=(0,0,0,0)
I=(1,0,0,0)
ONE=I+Z
W=(0,1,0,0)+Z
PI=Z+I


def add(*a):
    return tuple(sum(cs)%9 for cs in zip(*a))


def scale(c,x):
    return tuple(c*a%9 for a in x)


def quart(a,b):
    v=[0]*5
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[(i+j)%5]+=x*y
    return tuple((v[i]-v[4])%9 for i in range(4))


def mul(a,b):
    p,q=a[:4],a[4:]
    r,s=b[:4],b[4:]
    qs=scale(-3,quart(q,s))
    return add(quart(p,r),qs)+add(quart(p,s),quart(q,r),qs)


def power(a,n):
    r=ONE
    while n:
        if n%2:r=mul(r,a)
        a=mul(a,a)
        n//=2
    return r


def evaluate(cs,x):
    r=scale(0,ONE)
    for c in reversed(cs):
        r=add(mul(r,x),scale(c,ONE))
    return r


def rep(a):
    # Class of a principal unit modulo cubes; trace(w^j) is -1 for 1<=j<=3.
    assert tuple(i%3 for i in a[:4])==I
    q=a[4:]
    return a[:4]+tuple(x%3 for x in q)+((q[0]//3-sum(x//3 for x in q[1:]))%3,)


def enlarge(span,a):
    if rep(a) in span:return False
    for v in list(span.values()):
        av=mul(v,a)
        span[rep(av)]=av
        aav=mul(av,a)
        span[rep(aav)]=aav
    return True


def compute(params):
    alpha=scale(5,W)
    zeta=add(ONE,PI)
    units=json.loads(Path(__file__).with_name('rank-cert.json').read_text())['units']
    span={rep(ONE):ONE}
    glob=[]
    for a,b in units:
        r=(a[0]%2,b[0]%2)
        l=[(1,0),(0,1),(1,1)].index(r)
        u=mul(add(evaluate(a,alpha),mul(evaluate(b,alpha),zeta)), power(zeta,(-l)%3))
        h=power(u,80)
        if enlarge(span,h):glob.append([a,b,l,rep(h)])
    global_size=len(span)
    local={rep(ONE):ONE}
    local_basis=[]
    extras=[]
    # For any b in F_v with 3-adic unit b³−2 there is a linear
    # Hensel root x⁵=b³−2 with residue in F3. Compute it mod 9.
    for s,t in itertools.product(range(9), repeat=2):
        b=add(scale(s,ONE),scale(t,PI))
        target=add(power(b,3),scale(-2,ONE))
        if not target[0]%3:continue
        # unit group modulo 9 in F_v has exponent dividing 18; 5*11=55≡1.
        x=power(target,11)
        assert power(x,5)==target
        h=power(add(x,alpha),80)
        if enlarge(local,h):local_basis.append([1,s,t])
        if enlarge(span,h):extras.append([s,t,rep(h)])
    linear_size=len(span)
    eta=add(W,power(W,4))
    conjugate=add(scale(-1,ONE),scale(-1,eta))
    quadratic=[]
    for s,t,k,l in itertools.product(range(3),repeat=4):
        def lift(y):
            b=add(scale(s,ONE),scale(t,y),scale(k,PI),scale(l,mul(PI,y)))
            target=add(power(b,3),scale(-2,ONE))
            if not any(i%3 for i in target[:4]):return None
            x=power(target,29)
            assert power(x,5)==target
            return x
        x=lift(eta)
        if x is None:continue
        xp=lift(conjugate)
        h=power(mul(add(x,alpha),add(xp,alpha)),80)
        if enlarge(local,h):local_basis.append([2,s,t,k,l])
        if enlarge(span,h):quadratic.append([s,t,k,l,rep(h)])
    return dict(local_basis=local_basis,local_size=len(local),linear_size=linear_size,quadratic=quadratic,global_generators=glob,global_size=global_size,extras=extras,
                combined_size=len(span))


if __name__=='__main__':
    print(json.dumps(cached_exact(compute,{},inputs=['rank-cert.json','harness_cache.py']),indent=2))
