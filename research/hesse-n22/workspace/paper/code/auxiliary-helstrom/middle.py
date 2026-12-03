"""Exact middle-band finalist checks; no semidefinite solver is needed."""
from fractions import Fraction as F
from verify_directional import Interval as I
from theory import miniv,maxiv,bounds,white_flag,sicroof

def hesse(lam,w):
    # After the phase stabilizer twirl, the minimizing-cost minorant is diagonal.
    k=(1+w)/2;h=w
    m=lam+(1-lam)/4
    b0=k*m-h*lam;b1=k*m-h*(1-lam)/4
    m=(3-lam)/4
    l0=k*m-h*(1-lam)/2;l1=k*m-h*(1+lam)/4
    g=h*(1-lam)/(2*I(2).sqrt())
    U=maxiv([I(0),l0-b0]);V=maxiv([I(0),l1-b1])
    if (U*V).lo>=(g*g).hi:loss=U+V
    else:
        assert (U*V).hi<(g*g).lo
        t=maxiv([U,g])
        if V.lo>0:t=miniv([t,g*g/V])
        else:assert V.hi==0
        loss=t+g*g/t
    return 1-l0-l1+loss

def check():
    w=I(F(2,3)).sqrt()
    a3=hesse(F('.7'),w)
    assert bounds(a3,'.72046886910','.72046886911') and hesse(F('.3'),w).lo>a3.hi
    # B for nondegenerate Hesse in the band (top-ray POVM is already tight).
    ell=(1-w)/2
    assert (3*ell/4+(w-ell/4)*F('.7')).lo>F('.55903')
    v3=(1+w)/(4-2*w)
    ww,z=white_flag(3,v3,w)
    assert ww.lo>F('.55903')
    for d,wd in ((3,w),(4,I(F('.67058554076')))):
        m=d-1;alpha=F(2,5);b=(1-alpha)/m;lam=b+alpha;ell=(1-wd)/m
        gam=(m-1)*alpha/m;t=1/I(1-gam).sqrt();r=(1/I(1+m*gam).sqrt()-t)/d
        x=t+m*r;F0=lam*lam*x*x+(m-1)*b*b*t*t
        J=(lam*x*x+(m-1)*b*t*t)/m
        whiteA=ell+wd*F0-ell*J
        whiteR=ell+wd*4*m*lam/(d*d)-4*ell/(d*d)
        assert whiteA.hi<whiteR.lo and ell.hi<whiteR.lo
        assert bounds(whiteR,* (('.55901548','.55901550') if d==3 else ('.38411710','.38411712')))
        hv=wd/(m-1);k=hv+ell
        comp=1-k*(m-1)+hv*(4*b*(m-1)/m+4*alpha*(m-1)**2/m**2)
        assert comp.lo>(F('.72049') if d==3 else F('.49021'))
    W=F('.67058554076');hh=W/2;ll=(1-W)/3;kk=hh+ll;a=F(3,5);b=(1-a)/2
    line=min(kk*(a/3+2*b)-hh*a/3,kk*(b+a)-hh*b)
    plane=min(kk*(a/3+2*b)-hh*b,kk*(a+b)-hh*a)
    a4=1-line-2*plane
    assert F('.49019518025')<a4<F('.49019518026')
    assert ll+(W-2*ll/3)*a>F('.38413')
    r=I(F(8,9)).sqrt();aa=1/(3-4*w+2*r);bb=(1-aa)/2
    C4=1-2*aa*(1-w)
    assert (aa/3-bb).lo>0 and (bb-aa*(1-w)).lo>0
    y=aa*(1-w+1/I(3).sqrt())/2
    assert (2*bb+aa*(1-w)-y-(1-C4)).lo>0 and (2*bb-(1-C4)).lo>0
    assert bounds(C4,'.77340106107300','.77340106107303')
    assert F('.4')<((3*aa-1)/2).lo<((3*aa-1)/2).hi<F('.85')
    # Anisotropy of the flag-contact witnesses.
    for m,pm,prev in ((2,1+w,I(1)),(3,sicroof(),1+I(3).sqrt()/2)):
        h=pm-prev;cap=pm-m*h;v=((m+1)*cap/m-1+m*h)/(m-h)
        q=(1-v)/(m+1);b=q*(m*h-1);z=v*(1-h)-b
        L=(m*v+z)/(m*((m-1)*v+b)+m*z)
        alpha=(m*L-1)/(m-1)
        assert v.lo>b.hi and ((alpha.lo>F('.4') and alpha.hi<F('.85')) if m==2 else alpha.hi<F('.4'))
    print('Middle-band finite minima A,B,C:',float(a3.lo),'.559015488986...',float(v3.lo),
          float(a4),'.384117108152...',float(C4.lo))
