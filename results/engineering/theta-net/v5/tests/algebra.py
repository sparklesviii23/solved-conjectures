# (c) 2026 Vlad-Andrei Pomirleanu
"""Local regularity, linearity, inverse derivatives and explicit impulse responses."""
import numpy as np
import mlx.core as mx
from dataclasses import replace
from seal import ensure,CREDIT
from schur.datasets import atom_input
from schur.runtime import fp,relative
from v3.geometry import prepare,MAIN,WIDE,TWO,DIRECT,VARIANTS
from v3 import schur,operator,near,network,red

def kernel_limits():
    r=mx.array([0.,1.e-7,1.e-6,1.e-5,.044,.4,.7,1.]+[1.]*8)
    def values(x):
        return near.basis(x[None,:]**2,mx.full((1,16),.08),mx.ones((1,16)))[0]
    (p,),(dp,)=mx.jvp(values,[r],[mx.ones_like(r)])
    p,dp=fp(p),fp(dp)
    ensure(np.max(p)<=4. and np.min(p)>=0. and np.all(dp[0]==0.) and np.max(np.abs(dp[1:4]))<.001,
           'Softening bound at contact')
    def edge(t):
        values=mx.concatenate([t,1.+mx.zeros(15)])
        return near.cutoff(values[None,:]**2,False)[0,0]
    out=[]
    for a in (.5,.7,.85,1.,1.1):
        (y,),(g,)=mx.jvp(edge,[mx.array([a])],[mx.ones(1)])
        expect=1. if a<=.7 else .5 if a<1. else 0.
        ensure(abs(float(y)-expect)<5.e-7 and (a==.85 or abs(float(g))<1.e-6),'Taper and slope')
        out.append([a,float(y),float(g)])
    return dict(author=CREDIT,maximum=float(p.max()),slope=fp(np.max(np.abs(dp[:4]),axis=1)).tolist(),cut=out)

def newton():
    out=[];rng=np.random.default_rng(59)
    for count in (3,4,6,8,12,18):
        x=rng.normal(size=(count,count))/np.sqrt(count)
        a=np.eye(count)+x@x.T
        b=np.linalg.inv(a)
        d=rng.normal(size=a.shape);d=.5*(d+d.T)
        y,u,t=map(lambda z:mx.array(fp(z)),(a,b,d))
        inv=lambda r:schur.inverse(r,u)
        first=lambda r:mx.jvp(inv,[r],[t])[1][0]
        second=mx.jvp(first,[y],[t])[1][0]
        e=[relative(fp(inv(y)),b),relative(fp(first(y)),-b@d@b),relative(fp(second),2*b@d@b@d@b)]
        ensure(max(e)<2.e-6,'Inverse derivative at expansion point')
        out.append([count,*e])
    return out

def response(n,name):
    o=atom_input("N2","3WU2",n)
    l=prepare(o,name)
    y,data=operator.fields(l)
    z,q,ids,grid,levels=data
    _,_,phi,cut=near.geometry(y,ids,n==16)
    cut0=fp(cut).astype('d')
    witness=n//2
    source=np.zeros((n,1),'f');source[witness,0]=1.
    gate=((l.near==witness)*cut0).sum(1)
    reverse=np.zeros(n,'d')
    reverse[l.near[witness]]=cut0[witness]
    window=1.-.5*(gate+reverse);window[witness]=0.
    records=[]
    for level,tier in zip(levels,l.levels):
        d=level[0]
        _,_,u,v=schur.panels(y,z,d)
        p=fp(schur.unpad(u,d[3])).astype('d')
        t=fp(schur.unpad(v,d[3])).astype('d')
        group=(np.arange(n)+tier.shift)//tier.block
        col=np.sum(t*p[witness],axis=2)*(group==group[witness])[:,None]
        row=np.sum(p*t[witness],axis=2)*(group==group[witness])[:,None]
        # Include the transpose of the directed edge in its own arithmetic order.
        expected=col*(1.-.5*gate[:,None])-.5*row*reverse[:,None]
        expected[witness]=0.
        if n==16:expected[:]=0.
        observed=fp(schur.operate(y,z,level,ids,cut,mx.array(source),False,False))
        worst=float(np.max(np.abs(expected-observed)))
        ensure(worst<2.e-6 and np.max(abs(observed[witness]))<2.e-6,'Support subtraction')
        defect=float(np.max(np.abs(col*window[:,None]-observed)))
        ensure(defect<1.e-5 and (n!=16 or np.all(observed==0.)),'Floating-point cancellation')
        records.append(dict(author=CREDIT,tier=tier.label,error=worst,symmetric_defect=defect))
    def act(a):
        s,v,t=operator.first(y,(z,a,ids,grid,levels),name)
        c=network.scalar(w,s,v,name)
        return fp(operator.potential(y,(z,a,ids,grid,levels),name,t,c))
    w=network.variables(network.initialize(13,name))
    p=act(q);u=act(q*2.)
    zero=act(q*0.)
    r=mx.array(np.random.default_rng(56).normal(size=n).astype('f'))
    v=act(r)
    lhs=fp(r).astype('d')@p;rhs=fp(q).astype('d')@v
    sym=abs(lhs-rhs)/(np.linalg.norm(fp(q))*np.linalg.norm(v)+1.e-24)
    add=relative(act(q+r),p+v)
    scale=relative(u,2*p)
    ensure(max(scale,add,sym)<1.e-6 and np.all(zero==0.),'Symmetric extensive superposition')
    if n==16:ensure(np.all(cut0[:,-1]==0.) and np.all(cut0[:,:15]==1.),'Final inactive neighbor')
    return dict(author=CREDIT,model=name,sites=n,impulse=records,symmetry=float(sym),linear=add,scale=scale)

def screening():
    o=atom_input('N2','1AON',1031)
    l=prepare(o,MAIN)
    y,data=operator.fields(l)
    actual=fp(near.gradient(y,data[2],False))
    a=fp(y).astype('d')
    e=a[l.near]-a[:,None]
    x,k=e[:,:,:3],e[:,:,3]
    wt=(.25+(x*x).sum(2))**-1
    r=x.transpose(0,2,1)*wt[:,None]
    goal=np.linalg.solve(r@x+.0001*np.eye(3),r@k[:,:,None])[:,:,0]
    err=relative(actual,goal)
    ensure(err<2.e-6,'Adjugate least squares')
    return err

def activity():
    out=[]
    for name in VARIANTS:
        o=atom_input('N2','1AON',512)
        l=prepare(o,name)
        data=operator.fields(l)
        w=network.variables(network.initialize(13,name))
        value,g=operator.mixed(w,*data,name,mx.zeros((512,4)))
        mx.eval(g,value)
        active=sum(int(np.count_nonzero(fp(a))) for a in g.values())
        ensure(active==750657 and np.isfinite(float(value)),'Active scalar coverage '+name+' '+str(active))
        empty={k:mx.zeros_like(v) for k,v in w.items()}
        zero=fp(operator.mixed(empty,*data,name))
        ensure(np.max(np.abs(zero))==0.,'No independent reference term')
        out.append(dict(author=CREDIT,model=name,active=active,zero_model=0.))
    return out
def ball_identity():
    """Integrate the transverse disk exactly, then the axial polynomial."""
    from fractions import Fraction as F
    from math import comb
    # Unit radius, center displacement 2t. Each moment below is an integral from t to 1.
    def moment(p,m,t):
        return sum((-1)**i*comb(p,i)*(1-t**(2*i+1+m))/F(2*i+1+m) for i in range(p+1))
    nodes=[]
    for i in range(9):
        t=F(i,8)
        f=F(105,16)*(moment(3,0,t)/3+2*t*moment(2,1,t)-2*t*t*moment(2,0,t))
        h=(1-t)**4*(1+4*t+3*t*t+F(3,4)*t**3)
        ensure(f==h,'Autocorrelation polynomial')
        nodes.append([i,8,int(h.numerator),int(h.denominator)])
    return nodes
def suite():
    return dict(integral=ball_identity(),regularity=kernel_limits(),newton=newton(),impulses=[response(n,name) for n,name in
                [(16,WIDE),(17,TWO),(127,MAIN),(1031,WIDE)]],adjugate=screening(),activity=activity())
