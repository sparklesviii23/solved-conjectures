"""Pure integer interval proof of a three-overlap robust-triple estimate."""
from math import isqrt
from fractions import Fraction as F
from dataclasses import dataclass
T=1<<40
def hi(x,y):return -((-x)//y)
def md(a,b):return a*b//T
def mu(a,b):return hi(a*b,T)
def du(a,b):return hi(a*T,b)
def dl(a,b):return a*T//b
def sl(x):return isqrt(max(0,x)*T)
def su(x):return sl(x)+1
def ql(x):return F(x).numerator*T//F(x).denominator
def qu(x):return hi(F(x).numerator*T,F(x).denominator)
@dataclass(frozen=True)
class Shape:
    q: F
    K: F
    low: F
    high: F

sharp=Shape(F(8621,10000),F(44),F('2.815'),F('2.859'))
seven=Shape(F(1277,1500),F(79,2),F('2.791'),F('2.848'))
eight=Shape(F(1267,1500),F(73,2),F('2.780'),F('2.841'))
universal=Shape(F(21,25),F(139,4),F('2.774'),F('2.836'))
cases=((sharp,6),(seven,7),(eight,8),(universal,9))

def root(e,g,upper,L0):
    lo,up=sl(L0)-5,3*T
    # e and g monotonically increase the physical last root. Search
    # only above sqrt(9q), as imposed by the Phi condition.
    for _ in range(24):
        z=(lo+up)//2
        h=md(z,z)-3*T
        if upper: v=(md(h,h)//4)-2*mu(g,z)-e
        else:
            h=mu(z,z)-3*T
            v=hi(mu(h,h),4)-2*md(g,z)-e
        if v>0:up=z
        else:lo=z
    return up if upper else lo
def cert(box,params):
    L0,L1,C0,C1,lo,up,lim,K=params
    (a,A),(b,B),(c,C)=box
    if a>B or b>C or a>C:return True
    # Clip triangular ordering constraints with outward enclosing bounds.
    b=max(a,b);c=max(c,b);B=min(B,C);A=min(A,B)
    lows=(a,b,c);ups=(A,B,C)
    e0,e1=3*T-sum(ups),3*T-sum(lows)
    gmax=min(T, T-sum(lows)+2*su(mu(mu(A,B),C)))
    if gmax<0:return True
    varmin=sum(md(x,x) for x in (max(0,b-A),max(0,c-A),max(0,c-B)))//3
    varmax=hi(sum(mu(x,x) for x in (B-a,C-a,C-b)),3)
    dd0=max(dl(md(C0-e1,C0-e1)+K.numerator*varmin//K.denominator,4*L1),
            T-sum(ups)-2*su(mu(mu(A,B),C)),0)
    if dd0>gmax:return True
    dd1=min(gmax,max(du(mu(C1-e0,C1-e0)+hi(K.numerator*varmax,K.denominator),4*L0),
                      T-sum(lows)-2*sl(md(md(a,b),c)),0))
    g0,g1=sl(dd0),su(dd1)
    s0,s1=root(e0,g0,False,L0),root(e1,g1,True,L0)
    if s1<=lo:return True # analytical Phi/V cap, separately checked
    if s0>=up:return True # per-column loss on any failing triple
    b0=T-(md(s0,s0)-3*T)//6
    den0=md(s0,(md(s0,s0)-3*T)//2)-g1
    den1=mu(s1,hi(mu(s1,s1)-3*T,2))-g0
    if den0<=0:return False
    factor0,factor1=dl(s0,den1),du(s1,den0)
    means=[hi(2*x-sum(lows)+y,3) for x,y in zip(ups,lows)]
    d=[max(0,b0+mu(z, factor1 if z>=0 else factor0)) for z in means]
    x,y,z=sorted(d)
    if z>2*lim:return False
    if z>=x+y:return True
    den=2*(x*y+y*z+z*x)-(x*x+y*y+z*z)
    return 2*x*y*z <=lim*den
def verify(cfg=sharp):
    L0,L1=ql(9*cfg.q),qu(9*cfg.q)
    C0=md(L0-3*T,L0-3*T)//4
    C1=hi(mu(L1-3*T,L1-3*T),4)
    # C >= e on every Gram; all C-e interval squaring is monotone.
    assert C0>3*T
    # The trace-identity residual is strictly increasing on the search
    # interval for every physically possible singular-value product g<=1.
    s_floor=sl(L0)-5
    assert md(s_floor,md(s_floor,s_floor)-3*T)>2*T
    params=(L0,L1,C0,C1,ql(cfg.low),qu(cfg.high),ql(1-cfg.q),cfg.K)
    stack=[(((0,T),(0,T),(0,T)),0)]
    count=0;maxdepth=0
    while stack:
        bx,d=stack.pop()
        if cert(bx,params):
            count+=1;maxdepth=max(maxdepth,d);continue
        if d>=66:raise AssertionError((bx,d))
        k=d%3;a,b=bx[k];m=(a+b)//2
        for v in ((a,m),(m,b)):
            bb=list(bx);bb[k]=v;stack.append((tuple(bb),d+1))
    return count,maxdepth
if __name__=='__main__':print(verify())
