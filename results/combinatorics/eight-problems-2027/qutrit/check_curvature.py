"""Directed Taylor verification for the small patch of planar pairs."""
import runpy
from pathlib import Path
from fractions import Fraction as F

base = runpy.run_path(str(Path(__file__).with_name("check_family.py")))
I, rt = base['I'], base['rt']


class J:
    # Components in order scalar, h, k, hh, hk, kk
    def __init__(self,a,b=0,c=0,d=0,e=0,f=0):
        self.v = tuple(base['ii'](x) for x in (a,b,c,d,e,f))

    def __add__(self,r):
        if not isinstance(r,J):
            return J(self.v[0]+r,*self.v[1:])
        return J(*(a+b for a,b in zip(self.v,r.v)))
    __radd__=__add__

    def __neg__(self):
        return J(*(-x for x in self.v))

    def __sub__(self,r):
        return self+(-r)

    def __rsub__(self,r):
        return -self+r

    def __mul__(self,r):
        if not isinstance(r,J):
            return J(*(x*r for x in self.v))
        a,b,c,d,e,f = self.v
        x,y,z,t,u,v = r.v
        return J(a*x,b*x+a*y,c*x+a*z,d*x+2*b*y+a*t,
                 e*x+b*z+c*y+a*u,f*x+2*c*z+a*v)
    __rmul__=__mul__

    def chain(self,g,dg,d2g):
        a,b,c,d,e,f = self.v
        return J(g,dg*b,dg*c,dg*d+d2g*b*b,dg*e+d2g*b*c,dg*f+d2g*c*c)

    def sqrt(self):
        y=rt(self.v[0])
        return self.chain(y,1/(2*y),-1/(4*y*self.v[0]))

    def inv(self):
        y=1/self.v[0]
        return self.chain(y,-y*y,2*y*y*y)

    def __truediv__(self,r):
        return self*(r.inv() if isinstance(r,J) else 1/base['ii'](r))


def patch(h,k,B,P,V):
    A=(1-V)/3
    R=rt(B)
    b=h*3+B
    p=h*F(2,25)+P
    u=(1+b)*A
    X2=(u-p)/b
    Y2=p/b
    Z2=(b-u)/b
    XY=(X2*Y2).sqrt()
    Z=Z2.sqrt()
    T00=(1-X2)/2
    result=-X2+A
    for sign in [1,-1]:
        m=k*sign
        r=h+m+R
        s=m*F(21,4)
        l=m*5
        a=2*s/(1+s*s)
        c=(1-s*s)/(1+s*s)
        eta=(1-l*l)/(1+l*l)
        xi=2*l/(1+l*l)
        T11=(X2*Y2+Z2+2*a*XY*Z)/(2*(1-X2))
        T22=(X2*Z2+Y2-2*a*XY*Z)/(2*(1-X2))
        re=((XY+a*Z)*eta-Z*c*xi)/2
        im=((XY+a*Z)*xi+Z*c*eta)/2
        v=(re+im*rt(3))/2
        assert im.v[0]>v.v[0] and v.v[0]>0
        D=(r*r*T00+T11-2*r*v)/(1+r*r)
        t=T22/A-1
        assert t.v[0]>0
        cap=(T22-D)/t
        assert cap.v[0]>0 and cap.v[0]<(r*r/(1+r*r)).v[0]
        L=r*(1-cap).sqrt()-cap.sqrt()
        result+=t*(-L*L/(1+r*r)+2*A)
    _,_,_,a,b,c=result.v
    return a>0 and a*c>b*b


def cover(x,y,X,Y,B,P,V,depth=0):
    try:
        if patch(J(I(x,X),1),J(I(y,Y),0,1),B,P,V):
            return 1
    except (AssertionError,ValueError):
        pass
    assert depth<24, (x,y,X,Y)
    if X-x>=Y-y:
        m=(x+X)/2
        return cover(x,y,m,Y,B,P,V,depth+1)+cover(m,y,X,Y,B,P,V,depth+1)
    m=(y+Y)/2
    return cover(x,y,X,m,B,P,V,depth+1)+cover(x,m,X,Y,B,P,V,depth+1)


if __name__=='__main__':
    B,P,V=base['isolate']()
    assert rt(B)>F('.7237') and rt(B)<F('.7238')
    n=cover(F('-.00055'),F('-.0005'),F('.00055'),F('.0005'),B,P,V)
    print(n,"curvature cells")
