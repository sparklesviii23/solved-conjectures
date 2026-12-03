"""Exact check of the upgraded conditional pair on the archived physical tuple."""
import json
import sys
from fractions import Fraction as F
from math import isqrt
from zipfile import ZipFile

from deleted import identity_weights, multiply, projector, m


def verify(data):
    v=F(3,4)
    alpha=(1-v)/3
    projectors=list(map(projector,data['rays']))
    p=[w/3 for w in identity_weights(projectors)]
    costs=[]
    for ray, factors in zip(projectors,data['factors'],strict=True):
        kernel=m.mm(lambda i,j:m.sub((int(i==j),0),ray[i][j]))
        u=multiply(kernel,m.unpack(factors))
        a=multiply(u,m.mm(lambda i,j:m.bar(u[j][i])))
        assert m.is_psd(a) and multiply(ray,a)==m.eye(0)
        costs.append(a)
    weight=sum(pi*m.tr(a) for pi,a in zip(p,costs,strict=True))
    assert weight>0
    costs=[m.mm(lambda i,j:m.scale(1/weight,a[i][j])) for a in costs]
    s=list(map(m.tr,costs))
    assert min(s)>0 and sum(pi*si for pi,si in zip(p,s,strict=True))==1
    b=min(range(len(s)),key=s.__getitem__)
    assert F(39735,100000)<s[b]<F(39736,100000)

    for a,si in zip(costs,s,strict=True):
        # δ²=(λmax−λsecond)² on the two-dimensional support.
        delta_squared=2*m.tr(multiply(a,a))-si**2
        assert (1-2*F(17,100))**2*si**2<delta_squared<(1-2*F(11,100))**2*si**2

    def sqrt_lower(q):
        scale=10**12
        assert q>=0
        return F(isqrt(q.numerator*scale**2//q.denominator),scale)

    pivot=5
    rebate=m.tr(multiply(costs[b],projectors[pivot]))/2
    partial=alpha*s[pivot]-(F(1,2)-alpha)*s[b]+rebate
    for j in range(len(s)):
        ray_i,ray_j=projectors[pivot],projectors[j]
        x=m.tr(multiply(ray_i,ray_j))
        a=m.tr(multiply(costs[pivot],ray_j))
        bji=m.tr(multiply(costs[j],ray_i))
        root=sqrt_lower((1-x)*(a+bji)**2+x*(a-bji)**2)
        assert root**2<=(1-x)*(a+bji)**2+x*(a-bji)**2
        pair_mass_charge=(a+bji-root)/2
        partial+=F(3,2)*p[j]*(alpha*(1-x)*s[j]-pair_mass_charge)
    assert partial>F(113,1000)
    print("Archived 3/4 fixture, upgraded conditional pair gap > 113/1000 at pivot 5.")
    print("Fixture normalized minimum lies in (39735/100000,39736/100000); every secondary eigenvalue fraction lies in (11/100,17/100).")


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions before running this proof.")
    with ZipFile(sys.argv[0]) as archive:
        verify(json.loads(archive.read('reweighted_tuple.json')))
