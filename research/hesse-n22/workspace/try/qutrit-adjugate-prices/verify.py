"""Directed fixed-point interval proof for the unequal-price rank-one comparison.
Standard library. Run with assertions enabled.
"""
from math import isqrt
from fractions import Fraction as F
import sys
if not __debug__:raise RuntimeError('Assertions required')
S=10**19

def down(x):
    t=F(x)
    return t.numerator*S//t.denominator
def up(x):
    return -down(-F(x))
def box(a,b=None):
    if isinstance(a,J):return a
    return J(down(a),up(a if b is None else b))
class J:
    __slots__=('l','h')
    def __init__(self,l,h):
        assert type(l) is int and type(h) is int and l<=h
        self.l=l;self.h=h
    def __repr__(self):return f'[{self.l/S:.9g},{self.h/S:.9g}]'
    def __neg__(a):return J(-a.h,-a.l)
    def __add__(a,b):
        if type(b) is int:return J(a.l+S*b,a.h+S*b)
        return J(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __sub__(a,b):return a+-b
    def __rsub__(a,b):return b+-a
    def __mul__(a,b):
        if type(b) is int:
            return J(a.l*b,a.h*b) if b>=0 else J(a.h*b,a.l*b)
        if a.l>=0 and b.l>=0:return J(a.l*b.l//S,-(-a.h*b.h//S))
        m=(a.l*b.l,a.h*b.l,a.l*b.h,a.h*b.h)
        return J(min(m)//S,-(-max(m)//S))
    __rmul__=__mul__
    def __truediv__(a,b):
        if type(b) is int and b>0:return J(a.l//b,-(-a.h//b))
        return a*(box(1)/b) if type(b) is int else a*b.inv()
    def __rtruediv__(a,b):return a.inv()*b
    def inv(a):
        assert a.l>0
        return J(S*S//a.h,-(-S*S//a.l))
    def sq(a):
        lo=0 if a.l<=0<=a.h else min(a.l*a.l,a.h*a.h)
        return J(lo//S,-(-max(a.l*a.l,a.h*a.h)//S))
    def rt(a):
        assert a.l>=0
        return J(isqrt(S*a.l),isqrt(S*a.h)+1)
    def pos(a):return J(max(0,a.l),max(0,a.h))
    def mn(a,b):return J(min(a.l,b.l),min(a.h,b.h))
    def mx(a,b):return J(max(a.l,b.l),max(a.h,b.h))
v=box('.79312841385727','.79312841385728')
def cubic(a):return 72*a**3-36*a**2-18*a+1
assert cubic(F(v.l,S))<0<cubic(F(v.h,S)) and v.l>3*S//4
one=box(1);al=(1-v)/3;q=v+al
R0=3*q;B0=3*(3*q-1)/2;C0=B0.sq()-9*one/4
rt=(2*one/3).rt();r6=box(6).rt();r30=box(30).rt()
def test(d,r,p,refine=False):
    # d=||X||, r=sqrt(nu), p=3 sqrt(6) det(X)/d^3
    t=rt*d
    delta=d*p/(3*r6)
    d2=d.sq()
    gap=v-(q+al)*t
    if gap.l<=0:return False
    beta=1-(q+al)*t/v-3*q.sq()*t.sq()/(2*v*gap)
    if beta.l<=0:return False
    corr=(q+2*al).sq()/(24*v.sq()*beta)
    g=al*q/v*(1+3*al/v*delta+d2*corr+3*(al*t).sq()/(v*gap))
    R=R0+g*d2
    b=(3*g-1)/2;B=B0+d2*b
    tau=3+d2*(-6*delta+d2/4)
    cu=b*(B+B0)+3*(6*delta-d2/4)/4;c=C0+cu*d2
    u=-one/2+delta
    room=9*(g+R*(2*u+d2*u.sq()))/2-(c+C0)*cu
    # pair arrays V,W for the traceless adjugate contribution
    v0=2-delta*d2;v1=-(3-d2/2)*d/r6
    w0=(B*(R-2)-c/3)/2;w1=-B*d/r6/2
    def norm(a,b):
        # two interval extensions of the same quadratic form
        h=(a+b*p).sq()+(1-p.sq()).pos()*b.sq()
        j=(a.sq()+b.sq()+2*p*a*b).pos()
        return J(max(h.l,j.l),min(h.h,j.h)).rt()
    A=norm(v0,v1);W=norm(w0,w1);M=norm(v0-w0,v1-w1)
    T=norm(v0-3*w0,v1-3*w1);H=norm(3*v0-7*w0,3*v1-7*w1)
    op=(27*one/40).rt()*r
    ca=(one/12+op).mn(one/3)
    E2=(one/3+ca)*(M.sq()+2*W.sq())
    ft=T.sq()*ca
    g2=(E2+ft)/12+op*E2
    if refine:g2=g2.mn((E2+ft)/12+op*(T.sq()/9+A.sq()/18)+(2*one/3)*r.sq()*A.sq())
    m=(H*ca.rt()/12+rt*E2.rt()*op).sq()
    u0=M*(one/3+(one/12-op).pos()/2).rt()
    sub=(u0/12-op*E2.rt()).pos().sq()
    gmax=rt*(A+2*W)
    sig=(9*g2.mn(3*g2/4+gmax*g2.rt()*r)/2+27*m/2-27*sub).pos()
    e=norm(R-2,-d/r6)/2
    var=e.sq()/4
    rem=r6*d*e.sq()/2
    if c.l<=0 or tau.l<=0 or (1-t).l<=0:return False
    m0=c*9*(tau/3-2*d*A/r6)
    BM=r.sq().mx(one/6-4*r/r30);BN=3*r.sq()/2
    mt=m0+108*R*(1+d2*u).sq()*(BM+BN)
    svar=9*(1+3*(one/6+(box(5)/6).rt()*r).mn(one/3))/2
    f=sig.rt()+rem;h=svar.rt()*tau/3
    aa=(1-t)*(room-2*c*var)-f.sq()
    bb=(1-t)*mt-h.sq();k=f*h
    if bb.l<=0:return False
    # lower bound aa+bb*z^2-2*k*z on z=r/d, using endpoint or vertex
    a,b,k=aa.l,bb.l,k.h
    if b*r.l>=k*d.h:
        return a*d.h**2+b*r.l**2>2*k*d.h*r.l
    if d.l and b*r.h<=k*d.l:
        return a*d.l**2+b*r.h**2>2*k*d.l*r.h
    return a*b>k*k

def run(dmax,refine=False):
    stack=[((box(0,dmax),box(0,'0.409'),box(-1,1)),0)]
    count=dep=0
    while stack:
        b,h=stack.pop();count+=1;dep=max(h,dep)
        if test(*b,refine):continue
        if h>=42:raise ArithmeticError(b)
        widths=[(x.h-x.l)*w for x,w in zip(b,[12,25,1])]
        i=widths.index(max(widths))
        x=b[i];m=(x.l+x.h)//2
        for y in [J(x.l,m),J(m,x.h)]:stack.append((b[:i]+(y,)+b[i+1:],h+1))
    print('d <=',dmax,'refined',refine,'boxes',count,'depth',dep,'PASS',flush=True)
if __name__=='__main__':
    assert S*1000==10**22 and F(409,1000)**2>F(1,6)
    run('.2',True)
    # Negative diagnostics. Failure of an auxiliary lower bound on a point.
    print('without concentration refinement at d=.20, r=.0322, p=-1:',test(box('.20'),box('.0322'),box(-1),False))
    print('with refinement at d=.22, r=.0322, p=-1:',test(box('.22'),box('.0322'),box(-1),True))
