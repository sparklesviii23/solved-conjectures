"""Rational/interval scalar closure of the variance and trace-dispersion tests."""
from fractions import Fraction as F
from verify_directional import Interval as I
def verify_cover(cases):
    for (d,raw,table),w in zip(cases,(I(F(2,3)).sqrt(),I(F(str(cases[0][1]))),I(F('.67058554076')))):
        v=F(str(raw));t=(1-v)/d;R=1/t-d+1;L=1-(d-1)*t
        z=1-v/((1+(d-2)*w)/(d-1));assert 0<z.lo<=z.hi<1
        assert v>F(1,d-1) and L*R-t<R
        m=(1-z/(v*(1-z).sqrt())).hi
        lam=1/R;P=1+lam/(d-1);U=t*(1+lam*v);V=2*(1+lam)*L
        for k,(mu,nu,diagnostic) in enumerate(table):
            mu,nu=F(str(mu)),F(str(nu));assert nu>=0
            lo=1+(R-1)*k/len(table);hi=1+(R-1)*(k+1)/len(table)
            err=4*(1+lam)*t*(R-lo)
            for s in [F(1),hi,max(1,min(hi,(U*R+V-err)/(U+V)))]:
                f=min(U*(R-s),V*(s-1)+err)
                assert mu*d+nu*P>d*d*max(F(0),s*m+mu+nu*f)**2/(4*s)
        print('Unrestricted tilt / planting / binary lower:',d,v)
