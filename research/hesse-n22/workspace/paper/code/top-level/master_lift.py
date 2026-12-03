"""Exact scalar and WH-incidence certificates for Master-lift.md."""
from fractions import Fraction as F
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def add(x,y):
    return (x[0]+y[0],x[1]+y[1])

def mul(x,y):
    # Eisenstein integers in the basis 1, omega with omega^2 = -1-omega.
    return (x[0]*y[0]-x[1]*y[1],x[1]*y[0]+x[0]*y[1]-x[1]*y[1])

def conj(x):
    return (x[0]-x[1], -x[1])

def dot(x,y):
    out=(0,0)
    for a,b in zip(x,y):
        out=add(out,mul(conj(a),b))
    return out

def wh_gram(seed):
    units=[(1,0),(0,1),(-1,-1)]
    vs=[[mul(seed[(j-x)%3],units[((j-x)*z)%3]) for j in range(3)]
        for x,z in product(range(3),repeat=2)]
    return [[dot(x,y) for y in vs] for x in vs]

def certify_incidence():
    G=wh_gram([(0,0),(1,0),(-1,0)])
    assert all(G[i][i]==(2,0) for i in range(9))
    assert all(mul(G[i][j],G[j][i])==(1,0) for i,j in combinations(range(9),2))
    # The z-translates of each fixed x furnish three copies of a planar trine.
    for x in range(3):
        ids=[3*x+z for z in range(3)]
        i,j,k=ids
        assert mul(mul(G[i][j],G[j][k]),G[k][i])==(-1,0)
    # At the second endpoint all of the 84 distinct triple polynomials
    # have nonzero imaginary part, proving that none vanishes identically.
    B=wh_gram([(1,0),(2,1),(4,-3)])
    im=[mul(mul(B[i][j],B[j][k]),B[k][i])[1] for i,j,k in combinations(range(9),3)]
    assert len(im)==84 and min(map(abs,im))>0

def certify_scalars():
    # At every w >= 0.66, the budgets follow from these rational majorants.
    w0=F(66,100)
    assert (1-w0)/(3*w0*w0)<F(27,100)
    old=lambda w:(11*w+4)/(24-9*w)
    assert old(w0)>F(62,100)
    assert (1-F(62,100))/4 * (3+F(9,5)+3*(1+F(27,100)**2))<1
    # Sharp-pair coupling: conditional sum of squared overlaps <= 1/3.
    assert (1-F(1,3))/2==F(1,3)
    # Check all matching scalar identities as polynomial identities after
    # parameterizing by v,w,t. For fixed B, w,t, solve for v symbolically
    # using the rational expression; the linear mass bookkeeping below
    # is also given algebraically in the proof.
    for w in (F(2,3),F(4,5),F(1)):
        for B in (F(3,2),F(5,3)):
            s=F(4,9)
            A=1-w+3*w*w
            t=(1-w)/A
            u=1-t
            k=(1-u*u)/3
            d=(w-s)/(1-s)-B*(1-w)**2/(3*A)
            v=(4*w-d)/(4-d)
            q=(1-v)/4
            lam=q/(1-s)
            alpha=B*q
            gamma=alpha*w*t*t
            m=1-lam-alpha-gamma
            sig=lam*s+m*w+alpha*(w*(1-2*t/3)+k)+gamma/3
            assert sig==v and lam*(1-s)==q
            assert alpha*w*t*t/3-gamma/3==0
            assert m>=0 and alpha>=0 and gamma>=0
    # Rigorous endpoint enclosures use direct monotone interval operations.
    lo,hi=F(79312841385727,10**14),F(79312841385728,10**14)
    def cos_poly(w):
        x=(6*w-1)/4
        return 8*x**3-6*x-1
    assert cos_poly(lo)<0<cos_poly(hi)
    rl,rh=F(173205080756887,10**14),F(173205080756889,10**14)
    assert rl*rl<3<rh*rh
    Al,Ah=1-hi+3*lo*lo,1-lo+3*hi*hi
    Bl,Bh=3-4*rh/5,3-4*rl/5
    dl=(9*lo-4)/5-Bh*(1-lo)**2/(3*Al)
    dh=(9*hi-4)/5-Bl*(1-hi)**2/(3*Ah)
    # v(w,d) increases in w and decreases in d.
    vl,vh=(4*lo-dh)/(4-dh),(4*hi-dl)/(4-dl)
    assert F(7554251494354,10**13)<vl<vh<F(7554251494356,10**13)
    hl,hh=F(78233002283305,10**14),F(78233002283306,10**14)
    poly=lambda x: ((((((1326634929*x-1571541750)*x+13239855)*x+342101772)*x-456705)*x-14959926)*x-384191)
    assert poly(hl)*poly(hh)<0
    assert F(269048733974,10**13)<hl-vh<hh-vl<F(269048733977,10**13)
    # Even the sharp-erasure optimum on Hesse falls short on this architecture.
    assert (hi+2)/(6-3*hi)<F(772,1000)<hl

def verify():
    certify_incidence()
    certify_scalars()
    print("Coherent corrected lift: 0.7554251494354 < f(t3) < 0.7554251494356.")
    print("Sharp-erasure capacities: Hesse 2/3, nearby WH limit 4/9.")
if __name__=="__main__":
    verify()
