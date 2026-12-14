"""Rational check of a rectangular mesh and a covering calculation in two variables."""
import sys
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from fixed import J,F,S,box
import vertices
from itertools import product
from collections import Counter
one=box(1);m3=one/3;m8=one/8
def hull(x,y):
    return J(min(x.l,y.l),max(x.h,y.h))
def dual(t0,t1,r0,r1,G):
    # Bernstein ratios of the interpolated trace saving times T to 2*B.
    den=[0]*9;num=[0]*9
    for i,j,k,l in product(range(2),repeat=4):
        t=(t0,t1)[i];r=(r0,r1)[j];s=(t0,t1)[k];q=(r0,r1)[l]
        a=3*(i+k)+j+l
        num[a]+=G[2*i+j]*(1+s+s*q)
        den[a]+=2*t*(1+q+s*q)
    vals=[]
    for a,d in zip(num,den):
        if d:vals.append(a/d)
        else:assert a==0
    return box(min(vals),max(vals))
def shape(t,r):
    T=1+t*(1+r);Z=1+r*(1+t)
    return (1+t*t*(1+r*r))/(T*T),(1+r*r*(1+t*t))/(Z*Z)
def constants(radius):
    global err,o,pm,cplus,cminus,metric,mul,zerr,qerr
    err=box(radius)
    assert 0<=err.l and err.h<=S//100
    o=(27*one/40).rt()*err
    pm=one/9-4*err/3
    cplus=one/12+o
    cminus=one/12-o
    metric=3*one/16+3*o/2
    zerr=o+9*err.sq()/2
    eps=err/(box(2).rt()*pm)
    v=one/4-eps
    assert v.l>0
    dmax=(1-3*v+2*v*v.rt()).rt()
    t=box('.47434')
    c=(dmax+t/2)/(dmax+t).sq()
    a=c*t.sq().sq()-t*t.sq()/2
    assert a.h<0
    mu=t*3/2+c*(3*one/8-2*t.sq())+28*a/9
    # Conditional variation under the tilted average
    qerr=3*(c*zerr+9*(-a)*(7*one/9+4*err/3)*4*err/3)*cplus.rt()
    mul=mu
    assert mul.l>0
    # sqrt(D)/(2(1+sqrt(L))^2) <= .155
    lo=F(5874,10000);hi=F(58741,100000)
    assert (1+lo)**3<4<(1+hi)**3
    assert hi*(3-lo**2)/(4*(1+lo)**2)<F(155,1000)
def budget(t0,t1,r0,r1,G,verbose=False):
    fhi,nhi=shape(t0,r0)
    if 9*fhi-3<=F(1,25):return 'scalar'
    if r1<=F(217,2500):return 'plane'
    flo,nlo=shape(t1,r1)
    f=box(flo,fhi);n=box(nlo,nhi)
    b=dual(t0,t1,r0,r1,G)
    T=box(1+t0*(1+r0),1+t1*(1+r1))
    Z=box(1+r0*(1+t0),1+r1*(1+t1))
    t=box(t0,t1);r=box(r0,r1)
    def norm(a,b0):
        a=a/Z;b0=b0/T
        return (((1-t)*(a*r-b0)).sq()+((1-r)*(a-b0*t)).sq()+((1-t*r)*(a-b0)).sq())/3
    if b.l<=0 or b.h>=S:return False
    R=1-b*(1-f)
    u=(1-b).sq()
    c=u-3*n/4
    nL=box(nlo);nH=box(nhi)
    D2=norm(one/2,b)
    # First test
    a=(f-m3).pos().rt()
    mean=mul-qerr*a/2-box('.155')*metric*(f-m3)
    assert mean.l>0 and mean.h<3*S//4 and R.h<=S
    plain=(1-nL)*R.rt()*mean-u+3*nL/4-metric*D2-3*n*err.sq()/2
    if plain.l>0 and not verbose:return 'height'
    # Squared test
    if c.l<0:return False
    z=3*one/8-3*a*cplus.rt()*zerr
    raw=min(((1-N).sq()*R*z-(J(U,U)-3*N/4).sq()).l for N in (nL,nH) for U in (u.l,u.h))
    def sqnorm(i,j):
        return norm(i+j*(1-b)/2,i*(1-n)/2+j*(1-b)*b)
    X=sqnorm(one,0).rt()
    w2=sqnorm(0,one)
    M=sqnorm(one,-1).rt()
    T2=sqnorm(one,-3)
    H=sqnorm(3*one,-7).rt()
    E2=(m3+cplus)*(M.sq()+2*w2)
    g2=(E2+cplus*T2)/12+o*(T2/9+X.sq()/18)+err.sq()*X.sq()*2/3
    gmax=(2*m3).rt()*(X+2*w2.rt())
    s2=3*(g2-4*pm*cminus*w2)/4+gmax*g2.rt()*err
    m=(H*cplus.rt()/12+(2*m3).rt()*o*E2.rt()).sq()
    sub=(M*(m3+cminus/2).rt()/12-o*E2.rt()).pos().sq()
    sig=(9*s2/2+27*m/2-27*sub).pos()
    d2=metric*D2
    rest=(2*c*(d2+3*n*err.sq()/2)+(sig.rt()+(6*D2*d2).rt()+box(14).rt()*err*n/3).sq())
    if verbose:
        print('b',b,'R',R,'raw',raw/S,'D2',D2,'sig',sig,'plain',plain,'squared',raw/S-rest.h/S)
    if raw>rest.h:return 'squared'
    if plain.l>0:return 'height'
    return False
def cover(data,size,depth=6,stop=3):
    fails=[];rows=Counter()
    def descend(t0,t1,r0,r1,G,k):
        test=budget(t0,t1,r0,r1,G)
        if test:rows[test,k]+=1;return
        if k>=depth:
            fails.append((t0,t1,r0,r1,G))
            if len(fails)<=stop:
                print('miss',float((t0+t1)/2),float((r0+r1)/2))
                budget(t0,t1,r0,r1,G,True)
            return
        a,b,c,d=G;t=(t0+t1)/2;r=(r0+r1)/2
        e=(a+b)/2;f=(c+d)/2;g=(a+c)/2;h=(b+d)/2;m=(g+h)/2
        descend(t0,t,r0,r,(a,e,g,m),k+1)
        descend(t0,t,r,r1,(e,b,m,h),k+1)
        descend(t,t1,r0,r,(g,m,c,f),k+1)
        descend(t,t1,r,r1,(m,h,f,d),k+1)
    for i,j in product(range(size),repeat=2):
        G=[data[i+a,j+b] for a,b in product(range(2),repeat=2)]
        descend(vertices.node(i,size),vertices.node(i+1,size),F(j,size),F(j+1,size),G,0)
        if len(fails)>50:break
    print('terminal counts',sorted(rows.items()),'total',sum(rows.values()),'misses',len(fails))
    assert not fails
    return rows
if __name__=='__main__':
    size=int(sys.argv[1]) if len(sys.argv)>1 else 64
    constants(F(sys.argv[3]) if len(sys.argv)>3 else F(1,100))
    print("radius",err,"height",mul)
    data=vertices.read(size,here/('mesh%d.txt'%size))
    print(len(data),'checked noisy upper supports at',vertices.v)
    cover(data,size,int(sys.argv[2]) if len(sys.argv)>2 else 4)
    print('PASS')
