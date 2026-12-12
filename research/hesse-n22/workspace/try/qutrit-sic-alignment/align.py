"""Quantitative phased-SIC alignment from the design defect."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from boxes import *
if not __debug__:raise ValueError('Run without -O')
c=root(3)/2
half=B(1)/2
cc=B(3)/4
eps=B(1)/5000000
threshold=B(253)/500
goal=B(7)/400
def far(x,h=eps):
    e=x-half
    s=root(1-x.sq())
    A=5-4*x
    C=14*x-2*x.sq()-11
    D=2*(1+x)*s
    K=46*x-4*x.sq()-B(43)/4
    E=(145*h/A).hi()
    W=(357*h/root(A)).hi()
    U=(2790*h/A+6*E*(1+E)).hi()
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
    errors=[]
    for sign,delta in [(1,high(l,a)),(-1,high(m,b))]:
        du=(root(A)*root(E.sq()+delta.sq())).hi()
        # sqrt(3) |z-tau|, with z=x+i s
        dist=root(3*((x-half).sq()+(s-sign*c).sq()))
        poly=(2*root(A)*E+dist*delta).hi()
        gap=root(2+2*x).lo()
        less(du,B(1)/50,'perturbed sum')
        # Farthest root from tau is at least (gap-du)/3 away.
        d=(gap-du)/3
        for _ in range(3):
            f=(2*du/d.sq()).hi()
            d=high(d,(gap-f).lo())
        less(f,B(1)/50,'simple root')
        err2=(du+f).sq()+2*poly/d+f.sq()
        less(err2,B(1)/1000,'phase sum')
        err=B(61)/100*root(err2)+60*h
        less(err,goal,'alignment')
        errors.append(err.h)
    return errors
def cover(h=eps,thr=threshold):
    todo=[(thr.l,S,0)]
    n=0;deep=0
    worst=[(0,None),(0,None)]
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
    for sign,(val,x) in zip('+-',worst):
        print(sign,'max error ceiling in billionths',-(-val*10**9//S),'on',x)
if __name__=='__main__':cover()
