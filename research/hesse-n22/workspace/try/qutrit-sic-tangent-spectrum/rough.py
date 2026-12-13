"""Quantitative phased-SIC alignment from the design defect."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"qutrit-sic-alignment"))
from boxes import *
if not __debug__:raise ValueError('Run without -O')
c=root(3)/2
half=B(1)/2
cc=B(3)/4
eps=B(1)/25000
threshold=B(575)/1000
goal=B(36)/100
def far(x,h=eps):
    e=x-half
    s=root(1-x.sq())
    A=5-4*x
    C=14*x-2*x.sq()-11
    D=2*(1+x)*s
    K=46*x-4*x.sq()-B(43)/4
    E=(99*h/A).hi()
    W=(213*h/root(A)).hi()
    U=(1720*h/A+6*E*(1+E)).hi()
    less(E,e,'relative plane')
    radius=(s*(1-E/e)).lo()
    T=root(B(9)/2-5*radius.sq()+U).hi()
    less(c,T,'initial T')
    p=seg(half-E,half+E)
    def upper(sign):
        top=T
        for _ in range(12):
            t=seg(c,top)*sign
            v=low(top,high(c,4*D/A.sq())) if sign==1 else -c
            Q=K+A.sq()*v.sq()-8*D*v
            less(0,Q,'quadratic')
            M=abs(-36*A*p-4*A.sq()*p*(p.sq()+t.sq())+24*C*(p.sq()-t.sq())-48*D*p*t)
            trial=root(cc+M.hi()*E/Q.lo()).hi()
            if top.h<=trial.h:break
            top=trial
        return (top-c).hi()
    a,b=upper(1),upper(-1)
    g=high(a,b)
    lo=(c-root(cc-5*(2*c+g)*g-U)).hi()
    less(W+6*high(lo,g),2*c,'sign counts')
    l=m=lo
    for _ in range(8):
        sumsq=3*(high(l,a).sq()+high(m,b).sq())
        shift=(W+(U+sumsq)/(2*c))/2
        l=low(l,(shift+2*a).hi())
        m=low(m,(shift+2*b).hi())

    # lower bound on least eigenvalue of the triple by monotonicity on [0,.5]
    low0=B(0);high0=half
    for _ in range(14):
        s0=(low0+high0)/2
        if (s0*(B(3)/2-s0).sq()).h<((1+x)/4).l:low0=s0.lo()
        else:high0=s0.hi()
    sig=root(low0)
    less((B(48)/100).sq()+B(902)/100*h,sig.sq(),"triple eigenvalue")
    span=B(0);mx=B(0)
    m0=m
    for sign,delta in [(1,high(l,a)),(-1,high(m,b))]:
        du=(root(A)*root(E.sq()+delta.sq())).hi()
        # sqrt(3) |z-tau|, with z=x+i s
        dist=root(3*((x-half).sq()+(s-sign*c).sq()))
        poly=(2*root(A)*E+dist*delta).hi()
        gap=root(2+2*x).lo()
        less(du,B(1)/5,'perturbed sum')
        # Sum the three squared chord distances to tau.
        d=root((gap.sq()-2*du)/3)
        for _ in range(6):
            f=(2*du/d.sq()).hi()
            d=high(d,(gap-f).lo())
        less(f,B(3)/10,'simple root')
        err2=(du+f).sq()+2*poly/d+f.sq()
        less(err2,B(1)/2,'phase sum')
        m=(2/d.sq()).hi()
        # J bounds both signed group sums
        J=(W+(U+3*(high(l,a).sq()+high(m0,b).sq()))/(2*c))/2
        L1=low(3*delta,J+4*(a if sign==1 else b)).hi()
        L2=low(3*delta.sq(),L1*delta).hi()
        group=(1+2*m+2*m.sq())*A*(3*E.sq()+L2)+(2/d)*(6*root(A)*E+dist*L1)
        radius=root(2*err2/(3+root(9-err2)))/2
        mx=high(mx,(radius+17*h)/sig)
        span=span+2*group/(3+root(9-err2))
    less(mx,B(4)/10,'matching')
    full=root(100*h.sq()+((root(span)/2+49*h)/sig).sq())
    less(full,goal,'alignment')
    # Non-covariant singular value divided by sqrt(2).
    gamma=root((3-B(3)/2*x+3*c*s)/2)
    L=gamma*root(1-B(141)/100*full.sq())-B(382)/100*full
    less(B(3)/100,L,"transverse gap")
    rho=B(13)/1000
    N=B(72)/100*full+2*rho/3
    L2=gamma*root(1-N.sq())-root(N.sq()+4*full.sq()/9)-2*full-rho
    less(B(24)/100,L2,"refined gap")
    return [full.h,mx.h,-L.l,-L2.l]
def cover(h=eps,thr=threshold):
    todo=[(thr.l,S,0)]
    n=0;deep=0
    worst=[(0,None),(0,None),(-9*S,None),(-9*S,None)]
    while todo:
        l,u,depth=todo.pop()
        x=B(l,u)
        try:
            err=far(x,h)
        except Wide:
            if depth>=24:
                print('failed box',x)
                raise
            m=(l+u)//2
            todo.extend([(m,u,depth+1),(l,m,depth+1)])
            continue
        n+=1;deep=max(depth,deep)
        for j,y in enumerate(err):
            if y>worst[j][0]:worst[j]=y,x
    print('boxes',n,'depth',deep)
    for sign,(val,x) in zip(('total','peak','negative gap','negative refined'),worst):
        print(sign,'max error ceiling in billionths',-(-val*10**9//S),'on',x)
if __name__=='__main__':cover()
