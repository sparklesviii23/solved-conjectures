"""Rare-label deletion given exact survivor trace intervals."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys


BANDS=[
    ('0.726','0.114','0.140','0.057',[[5090762,-1857430,-6887655],[6371603,-2769153,-8451286]]),
    ('0.730','0.120','0.132','0.0659',[[5447395,-2075769,-7265834],[6040558,-2486056,-7993728]]),
    ('0.733','0.123','0.130','0.0724',[[5626582,-2140321,-7469913],[5973472,-2388223,-7888715]]),
    ('0.740','0.136','0.155','0.0876',[[6243318,-2463963,-8134277],[7190436,-3160573,-9268897]]),
    ('0.746','0.140','0.148','0.1006',[[6520544,-2599390,-8397916],[6921337,-2886477,-8878568]]),
    ('0.762','0.162','0.174','0.1349',[[7702760,-3128515,-9632865],[8311974,-3616906,-10329570]])]

# Polynomial centers, absolute cross bounds and strengthened deletion limits for
# the particular all-distinct projective mixture, in matching order.
CROSS = [
    ('-0.1298','0.0235','0.246'),
    ('-0.1271','0.0207','0.277'),
    ('-0.1271','0.0198','0.294'),
    ('-0.1474','0.0248','0.307'),
    ('-0.1446','0.0225','0.338'),
    ('-0.1691','0.0268','0.376'),
]

def verify_cross(band, cross, star):
    v,lo,hi=map(F,band[:3])
    center,mass,t=map(F,cross)
    par=star.parameters(star.STAR)
    _,_,c,e,f,g,L,_,J,K=par[:10]
    def coeffs(x):
        u=(x-F(1,3))**2
        z=F(2,3)*(x-F(1,3))
        single=F(2,3)*(e-g-c+(2*g-f)*x)-2*L-J*z-2*K*u
        swapped=F(2,3)*(c+f-e-g)+2*L*x+J*u+2*K*z
        return single,swapped
    def chart(x):
        _,_,_,diag,off,h,_=star.minors(par,F(1),x,F(0),F(1))
        other=off[1][0]
        return diag[0]-diag[2]+(1-2*x)*other,other,h
    for x in (F(i,5) for i in range(6)):
        assert coeffs(x)==chart(x)[:2]
    h0=chart(F(0))[2];h1=chart(F(1))[2]
    assert h0<=h1 and par[7]>=0 # positive quadratic coefficient in h(x)
    for p in (lo,hi):
        for r in (lo,hi):
            def residual(x):
                single,swapped=coeffs(x)
                return mass*mass-x*(1-x)*(r*single-p*swapped-center)**2
            star.positive_polynomial(residual,6,0,1)
    tau=1-3*hi**2*h1-9*hi*(h0*(1-lo)+(h1-h0)*(F(1,3)-lo))
    assert tau>0
    k=mass*(1-lo)/tau
    a=(1-v)/3
    s=root(1-t)
    r=(1-s)/(1+s)
    assert a+(1-a)*r*r+2*k*r<F(1,10)
    print('All-distinct mixture passes with omitted norm',t)

def root(q):
    d=10**12
    return F(isqrt(q.numerator*d**2//q.denominator),d)


def main():
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'recovery/verify_recovery.pyz'))
    from verify import check_bands, star
    split=dict(v='0.70', low='0.0784', high='0.1568',
               coefficients=[[3054970,-602465,-4707067],[6881609,-3475324,-9385648]])
    check_bands([split]+[dict(v=v,low=l,high=h,coefficients=c) for v,l,h,s,c in BANDS])
    assert F(split['high'])==2*F(split['low']) and 3*F(split['low'])==F(147,625)
    print('Every physical frame with all positive effect traces at least 147/625 passes at 0.70 by splitting.')
    a=F(1,10)
    for v,l,h,t,_ in BANDS:
        b=(1-F(v))/3
        r=root(a*(1-b))-root(b*(1-a))-F(1,10**12)
        assert 0<r<1 and 4*r/(1+r)**2>F(t)
    for row,cross in zip(BANDS,CROSS,strict=True):
        verify_cross(row,cross,star)
    print('All six rare-label deletion radii and strengthened all-distinct tests pass at 0.70.')


if __name__=='__main__':
    main()
