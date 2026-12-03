"""Additional algebra for the certificates and selectable auxiliary effects."""
from fractions import Fraction as F
from itertools import product
from verify_directional import Interval as I

def check():
    # Hermitian Gram-channel bound from orthogonal projection to Sym^2.
    # For unit e,r, ||Sym(e tensor r)||^2=(1+|<e,r>|^2)/2.
    for d in (3,4):
        m=d-1
        for w,r in product(map(F,range(3)),repeat=2):
            l=(1-w)/m;h=w/(m-1);k=h+l
            assert (m-1)*k-h==(m-2)*h+(m-1)*l
            # Repeated reduction has depolarizing coefficient 1/(m-1)^2.
            assert ((m-2)*r+1)/(m-1)**2 == (1-1/F(m-1)**2)*r/m+1/F(m-1)**2
        vb=F('.55868' if d==3 else '.30527')
        u,aa,bb=(F('.757'),F('.715'),F('-.056')) if d==3 else (F('.723'),F('.765'),F('-.021'))
        from verify_dual_polar import certify_weights
        certify_weights(d,u,aa,bb)
        lam=(1-vb)/(m*(1-u))
        P=lam**2+(1-lam)**2/(d-2)
        assert F(1,m)<lam<1 and P-F(m*m+1,d*d)>(1-F(1,d*d))*vb**2
        # Smooth dominating envelope in the orthogonal block examples.
    w=I(F(2,3)).sqrt();r=I(F(8,9)).sqrt()
    a=1/(3-4*w+2*r)
    assert (1-2*a*(1-w)).lo>F('.75804')
    assert F(1,2)<r.lo and w.hi<1
    # Coordinate anti optimum by assigning the residual auxiliary columns
    # to distinct other labels (a cyclic derangement within the complement).
    for d,wd,target in ((3,w,F('.68120')),(4,I(F('.67058554076')),F('.427'))):
        ell=(1-wd)/(d-1);h=wd/(d-2)
        assert (1-(d-2)*(h+ell)+h).lo>target
    # Trace preservation for a flag mixed between m-useful and
    # (m-1)-useful strategies at visibility v.
    for m,v in product((2,3),map(F,range(3))):
        q=(1-v)/(m+1)
        assert m*q+v+q==1 and 1-(v+q)==m*q
    # Counterexample: trine obtained by centering any face of a Bloch tetrahedron.
    g=F(-1,3);cen=(1+2*g)/3
    assert 1-cen==F(8,9) and (g-cen)/(1-cen)==F(-1,2)

    # Full-portfolio and narrower recursive-standard interpretations.
    u=I(F(2,3)).sqrt();aa=1/(3-2*u);bb=(1-aa)/2
    W=I(F('.67058554076'));hh=W/2;ell=(1-W)/3;kk=hh+ell
    from theory import miniv
    line=miniv([kk*(aa/3+2*bb)-hh*aa/3,kk*(aa+bb)-hh*bb])
    plane=miniv([kk*(aa/3+2*bb)-hh*bb,kk*(aa+bb)-hh*aa])
    assert (1-line-2*plane).hi<aa.lo
    assert (1-W*aa/3-ell*(7*aa/3+4*bb)).hi<aa.lo
    assert F('.73152523608')<aa.lo<=aa.hi<F('.73152523609')
    # Both anti-optimal and standard planting include all-j complement labels.
    for d,w,v in ((3,u,F('.551606')),(4,I(F('.59419')),F('.32467')),
                  (4,W,F('.33173'))):
        r=I(d/(1-v)-d+1).sqrt()
        m0=4*r/(d*(1+r)*(1+r));K=(1+w/(d-2))/(d-1)
        assert (1-v/K-v*(1-m0)).lo>0
    # Loewner sandwich for singular-safe cost whitening, and conditional
    # white-score formula after the tensor-Sym upper bound.
    for d in (3,4):
        for w,S,U,G in product(map(F,range(3)),repeat=4):
            ell=(1-w)/(d-1)
            assert S+(d-1)*U-d*((1-ell)*U-w*G+ell*(U+G)/2)==S-(1-d*ell/2)*U+d*(w-ell/2)*G
