"""Computer-assisted part of RADIUS.md: silent seamounts for every foot radius above an explicit number.

The unit of length is H (depth of the ocean floor).  Parameters: eps = 1/R, R = foot radius - 1; m = (1 - h/H)/2; F^2.
usage: python check_radius.py            all checks (about one minute, 3 processes)
All statements marked PROOF are checked with outward rounding.  Statements marked TEST are floating-point tests of the program and prove nothing.
"""
import os
for v_ in ('OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','OMP_NUM_THREADS'): os.environ[v_]='1'
import sys, time
from multiprocessing import Pool
import numpy as np

# ---------------------------------------------------------------- 1. interval arithmetic and differentiation
INF=np.inf; RND=[False]
class I:                                              # intervals; with RND on, every operation is rounded outward
    __slots__=('l','h'); __array_ufunc__=None
    def __init__(s,l,h=None): s.l=np.asarray(l,float); s.h=s.l if h is None else np.asarray(h,float)
    def __neg__(s): return I(-s.h,-s.l)
    def __add__(s,o): o=iv(o); return out(s.l+o.l,s.h+o.h)
    __radd__=__add__
    def __sub__(s,o): o=iv(o); return out(s.l-o.h,s.h-o.l)
    def __rsub__(s,o): return iv(o)-s
    def __mul__(s,o):
        if not isinstance(o,I) and np.ndim(o)==0: return out(s.l*o,s.h*o) if o>=0 else out(s.h*o,s.l*o)
        o=iv(o); a=s.l*o.l; b=s.l*o.h; c=s.h*o.l; d=s.h*o.h
        return out(np.minimum(np.minimum(a,b),np.minimum(c,d)),np.maximum(np.maximum(a,b),np.maximum(c,d)))
    __rmul__=__mul__
    def inv(s):
        if not np.all((s.l>0)|(s.h<0)): raise ZeroDivisionError
        return out(1/s.h,1/s.l)
    def __truediv__(s,o): return s*iv(o).inv()
    def __rtruediv__(s,o): return iv(o)*s.inv()
    def sq(s):
        a=np.abs(s.l); b=np.abs(s.h); lo=np.where((s.l<=0)&(s.h>=0),0.,np.minimum(a,b)); hi=np.maximum(a,b); r=out(lo*lo,hi*hi); r.l=np.maximum(r.l,0); return r
    def sqrt(s):
        if not np.all(s.l>=0): raise ZeroDivisionError
        r=out(np.sqrt(s.l),np.sqrt(s.h)); r.l=np.maximum(r.l,0); return r
    def __getitem__(s,k): return I(s.l[k],s.h[k])
    def mag(s): return np.maximum(np.abs(s.l),np.abs(s.h))
def iv(o): return o if isinstance(o,I) else I(o)
def out(l,h): return I(np.nextafter(l,-INF),np.nextafter(h,INF)) if RND[0] else I(l,h)
def pm(r): return I(-r,r)
def mid(e): return (e.l+e.h)/2
def split(e): m=mid(e); return m,np.maximum((I(e.h)-m).h,(I(m)-e.l).h)      # center, radius
def rsum(*t):                                         # upper bound of a sum of products of nonnegative numbers
    s=I(0.)
    for a in t: s=s+(I(a[0])*I(a[1]) if isinstance(a,tuple) else I(a))
    return s.h
def cum(g):                                           # (B,N) -> (B,N+1): partial sums from the left, with a bound for the rounding of the sum
    z=np.zeros(g.l.shape[:-1]+(1,)); l=np.concatenate([z,np.cumsum(g.l,-1)],-1); h=np.concatenate([z,np.cumsum(g.h,-1)],-1)
    if RND[0]:
        n=g.l.shape[-1]; e=2.0**-50*n*np.sum(g.mag(),-1)[...,None]; l=np.nextafter(l-e,-INF); h=np.nextafter(h+e,INF); l[...,0]=0; h[...,0]=0
    return I(l,h)
def rev(g): return I(g.l[...,::-1],g.h[...,::-1])
def halves(f,df,dy):
    """integrals over [0,y_i] and [y_i,2] (y_i = middle of cell i) of a function f_i+df_i(y-y_i)"""
    g=f*dy; hf=g*0.5; q=0 if df is None else df*(dy*dy/8); L=cum(g)[...,:-1]+(hf-q); Rr=rev(cum(rev(g))[...,:-1])+(hf+q); return L,Rr
def total(f,dy): return cum(f*dy)[...,-1:]
def ln(u):                                            # logarithm on [1/2,8]: 8 atanh((x-1)/(x+1)), x = u^(1/4)
    if not (np.all(u.l>=.5) and np.all(u.h<=8)): raise ZeroDivisionError
    def one(x):
        x=I(x).sqrt().sqrt(); t=(x-1)/(x+1); t2=t.sq(); s=I(np.zeros_like(x.l))
        for k in range(14,-1,-1): s=s*t2+I(1.)/I(2.*k+1)
        return (s+pm(2e-18))*t*8                      # the terms k >= 15 are below 2e-18
    return I(one(u.l).l,one(u.h).h)
def exps(x):                                          # exponential on [-1/2,1/2], Taylor
    if not np.all(x.mag()<=.5): raise ZeroDivisionError
    s=I(np.ones_like(x.l))
    for k in range(18,0,-1): s=s*x/I(float(k))+1
    return s+pm(1e-22)
E1=I(2.718281828459045,2.7182818284590455)            # contains e
class D:                                              # value and gradient (forward differentiation) with interval entries
    __slots__=('v','g'); __array_ufunc__=None
    def __init__(s,v,g): s.v=v; s.g=g
    def __neg__(s): return D(-s.v,-s.g)
    def __add__(s,o): return D(s.v+o.v,s.g+o.g) if isinstance(o,D) else D(s.v+o,s.g)
    __radd__=__add__
    def __sub__(s,o): return D(s.v-o.v,s.g-o.g) if isinstance(o,D) else D(s.v-o,s.g)
    def __rsub__(s,o): return D(o-s.v,-s.g)
    def __mul__(s,o): return D(s.v*o.v,s.g*o.v+o.g*s.v) if isinstance(o,D) else D(s.v*o,s.g*o)
    __rmul__=__mul__
    def rec(s): i=s.v.inv(); return D(i,s.g*(-(i.sq())))
    def __truediv__(s,o): return s*o.rec() if isinstance(o,D) else s*iv(o).inv()
    def __rtruediv__(s,o): return s.rec()*o
    def sq(s): return D(s.v.sq(),s.g*(s.v*2))
    def sqrt(s): r=s.v.sqrt(); return D(r,s.g*(I(0.5)/r))
SV=('a0','g0','s0','sm','d0','dm','Ja','Jg','Ka','Kg','Ta','Tg','Ua','Ug','P0','P1','Q0','qd'); PV=('eps','m','F2')
EV=tuple(a+j+t for a in 'wpq' for j in 'm0' for t in 'ag'); VARS=SV+PV+('y',)+EV; NV=len(VARS); IX={q:i for i,q in enumerate(VARS)}
RN=('s','d0','ds','dg','f'); KEYS=RN+('qd',)
def q_(a,b): return I(float(a))/I(float(b))
def statics(eps,y):                                   # A, B-1, A', B', int A, int B, int yA, int yB
    ey=eps*y; O2=1+ey; O=O2.sqrt(); iO=1/O; o1=O+1; eta=y/o1; d=eps*eta; i3=iO/O2; e2=eta.sq()
    return ((y+ey*y*0.5)*iO, (ey*(ey/(o1.sq()*2)+ey*0.25))*iO, (3*O+i3)*0.25, 3*eps*(ey*(ey+2))*i3*0.125, e2*(2+d*(2+d*(1+d*q_(1,5)))), eta*(2+d*(1+d*(1+d*(0.5+d*q_(1,10))))),
        e2*eta*(d*(d*(d*(d*q_(1,7)+1)+q_(14,5))+4)+q_(8,3)), e2*(d*(d*(d*(d*(d*q_(1,14)+0.5)+q_(7,5))+2)+2)+2))
def program(u,at0=False):
    """new rates (s,d0,ds,dg,f) at one label from the state u; at0: new value of qd, at y=0"""
    a0,g0,s0,sm,d0,dm,Ja,Jg,Ka,Kg,Ta,Tg,Ua,Ug,P0,P1,Q0,qd,eps,m,F2,y=(u[k] for k in SV+PV+('y',))
    A,B1,dA,dB,AI,BI,AK,BK=statics(eps,y); B=B1+1; Q1=P0*P1+qd; c1=P0*B1+P1*A; a1=c1+P0; d1=P0*dB+P1*dA; g1=Q0*B+Q1*A
    l0=y-s0; lm=s0-sm; I0a=Ta-Ja+P0*BI+P1*AI; I0g=Tg-Jg+Q0*BI+Q1*AI; K0a=Ua-Ka+P0*BK+P1*AK; K0g=Ug-Kg+Q0*BK+Q1*AK; e316=eps.sq()*I(0.1875); em=eps*m
    def point(j,p,q,l,va0,vg0,Gp,Gq,Hp,Hq,Ia,Ig,Ma,Mg):
        x=(p+q)*0.5; ex=eps*x; w3=ex+1; iw=1/w3; vp=w3.sqrt(); ip=1/(eps*p+1); iq=1/(eps*q+1); mp=ip*iw; mq=iq*iw; h5=eps*0.5; u2=(eps*l*iw*0.5).sq()
        ca=Ma-x*Ia; cg=Mg-x*Ig; bp=h5*mp*(ip+iw); bq=h5*mq*(iq+iw); bw=eps*mp*iq; mw=iw.sq()*(u2*0.5+1); el=e316*l       # first moments, slopes of the weights
        w=u['w'+j+'a']-el*(mw*Ia-bw*ca); va=va0+w; vg=vg0-el*(mw*Ig-bw*cg)+u['w'+j+'g']
        pa=e316*(mp*(Ia if Gp is None else Gp*l+Ia)-bp*ca)+u['p'+j+'a']; pg=e316*(mp*(Ig if Hp is None else Hp*l+Ig)-bp*cg)+u['p'+j+'g']
        qa=e316*(mq*(Gq*l+Ia)-bq*ca)+u['q'+j+'a']; qg=e316*(mq*(Hq*l+Ig)-bq*cg)+u['q'+j+'g']
        h=em*(va*0.5+eps*F2*m*vg); W1=ex*(ex*(ex+3)+3)/(w3*vp+1)+h       # W1 = varpi^2 E - 1
        return ex/(vp+1)+h*iw,(w-va0*W1+em*vg*0.5)/(W1+1),pa,qa,pg,qg   # E-1, psi-v0, kernel terms
    Em,rm,pam,qam,pgm,qgm=point('m',sm,s0,lm,a0,g0,None,a0,None,g0,Ja,Jg,Ka,Kg); E0,r0,pa0,qa0,pg0,qg0=point('0',s0,y,l0,a0+a1,g0+g1,a0,a1,g0,g1,I0a,I0g,K0a,K0g)
    p0=a0+a1+r0; iE0=1/(E0+1); iEm=1/(Em+1)
    if at0:
        dd=((qa0-d1)*iE0*m*2+1)/(1-m*2*pa0*iE0); return r0*P1-p0*(dd*pa0+qa0)+(dd*pg0+qg0)
    De=a1+r0-rm; iD=1/De; k0a=d0*pa0+qa0; k0g=d0*pg0+qg0; kma=dm*pam+d0*qam; kmg=dm*pgm+d0*qgm
    Sig=(a0+rm)*kma+p0*k0a-kmg-k0g; q0=(P0.sq()-Q0)*dB-qd*dA; da=(d1*(a0+c1)+r0*d1+q0-Sig)*iD
    t0=m*(da-d1+k0a)*iE0; d0n=t0*2+1; ds=(da*(iE0+(Em-E0)*iE0*iEm)+(k0a-d1)*iE0*2+kma*iEm)*m*2+2
    return dict(s=(d1*(r0*(a0-P0)-rm*(a0+c1))+a1*(Sig-q0))*iD/a1.sq(),d0=d0n,ds=ds,dg=Q0*dB+Q1*dA+p0*(da-d1+k0a)-k0g,f=-(da*Em*iEm)-(d1-da)*E0*iE0-k0a*iE0-kma*iEm,De=De,E0=E0,Em=Em)
def phi_at(P0,P1,B1,A):                               # P0 (z ln z - z + 1), increasing in z >= 1
    z=1+B1+P1/P0*A
    def ph(zz): zz=I(np.maximum(zz,1.)); return zz*ln(zz)-zz+1
    return P0*I(np.maximum(ph(z.l).l,0.),ph(z.h).h)

# ---------------------------------------------------------------- 4. the state, its derivatives, and the self-map
class Box:
    """parameters eps in ec+-er, m in mc+-mr, F^2 in Fc+-Fr (arrays of length B); N cells"""
    def __init__(s,ec,er,mc,mr,Fc,Fr,N): s.p=dict(eps=(ec,er),m=(mc,mr),F2=(Fc,Fr)); s.B=len(ec); s.N=N; s.dy=2.0/N
    def col(s,q,k): return s.p[q][k][:,None]
def lincomb(*t):
    s=t[0][0]*t[0][1]
    for a,b in t[1:]: s=s+a*b
    return s
def center_state(bx,c,dc):
    """state at the middle of each cell, for the center rates and the center parameters (enclosures)"""
    dy=bx.dy; N=bx.N; o=I(np.ones((bx.B,N))); r={q:I(c[q]) for q in KEYS}; d={q:I(dc[q]) for q in RN}; ec=I(bx.col('eps',0)); yc=I(((np.arange(N)+.5)*dy)[None,:])
    H={q:halves(r[q],d[q],dy) for q in RN}; Tt={q:total(r[q],dy) for q in RN}
    A2,B2,*_=statics(ec,I(2.0)); A,B1,*_=statics(ec,yc); V=A2/(E1*exps(Tt['s'])-1-B2); P1=(2-Tt['f'])/(A2+B2*V); P0=P1*V; s0,s1=I(mid(P0)),I(mid(P1))
    z=1+B1+P1/P0*A; L=ln(z); a0=phi_at(s0,s1,B1,A)+((B1+1)*L-z+1)*(P0-s0)+A*L*(P1-s1)-(P0*(B1+1)+P1*A)*H['s'][0]
    return dict(a0=a0,g0=H['dg'][0],s0=-H['d0'][1],sm=-(H['d0'][0]+H['ds'][1]),d0=r['d0'],dm=r['ds']-r['d0'],P0=P0*o,P1=P1*o,Q0=Tt['dg']*o,qd=r['qd']*o)
def coeffs(bx,rt,yb,whole=False):
    """derivatives of the state with respect to the integrals of the rates and to eps, over the box rt of rates; whole: for all y in the cell"""
    dy=bx.dy; eb=I(bx.col('eps',0))+pm(bx.col('eps',1)); A2,B2,*_=statics(eb,I(2.0)); A,B1,*_=statics(eb,yb)
    def de(y): O=(1+eb*y).sqrt(); O3=O*(1+eb*y); return eb*y.sq()*y/(O3*4), y*(3*eb*y*(2+eb*y))/(O3*8)      # dA/deps, dB/deps
    IS2=total(rt['s'],dy); IS=halves(rt['s'],None,dy)[0]; IS=IS+pm(rsum((rt['s'].mag(),dy/2))) if whole else IS; X=E1*exps(IS2); U=X-1-B2; V=A2/U; w=1/(A2+B2*V); Jm=2-total(rt['f'],dy); P1=Jm*w; P0=P1*V; vS=-(V*X)/U
    k=dict(P1f=-w); k['P1s']=-(P1*B2*w*vS); k['P0f']=V*k['P1f']; k['P0s']=V*k['P1s']+P1*vS
    z=1+B1+V.inv()*A; L=ln(z); B=B1+1; h0=B*L-z+1-IS*B; h1=A*(L-IS); k['a1']=P0*B+P1*A; k['af']=h0*k['P0f']+h1*k['P1f']; k['as']=h0*k['P0s']+h1*k['P1s']
    Ae2,Be2=de(I(2.0)); Ve=Ae2/U+A2*Be2/U.sq(); P1e=-(P1*w*(Ae2+Be2*V+B2*Ve)); P0e=P1e*V+P1*Ve; Ae,Be=de(yb)
    k['eps']=dict(P0=P0e,P1=P1e,a0=(L-IS)*(P0*Be+P1*Ae)+h0*P0e+h1*P1e); k['L']=L-IS; k['P0'],k['P1']=P0,P1
    return k
def response(bx,k,v):
    """first-order change of the state at y_i for the change v of the rates (constant on cells)"""
    dy=bx.dy; H={q:halves(v[q],None,dy) for q in RN}; T={q:total(v[q],dy) for q in RN}
    return dict(P1=k['P1f']*T['f']+k['P1s']*T['s'],P0=k['P0f']*T['f']+k['P0s']*T['s'],a0=k['af']*T['f']+k['as']*T['s']-k['a1']*H['s'][0],g0=H['dg'][0],Q0=T['dg'],s0=-H['d0'][1],sm=-(H['d0'][0]+H['ds'][1]),d0=v['d0'],dm=v['ds']-v['d0'],qd=v['qd'])
def step(bx,c,dc,cp,rho,Gam=None,need='radius'):
    """c, dc: center rates and their slope in y; cp[v]: change of the center per unit of the parameter v; rho: radii.  Returns the radii of the image."""
    B,N,dy=bx.B,bx.N,bx.dy; o=np.ones((B,N)); O=I(o); k_=np.arange(N); yc=((k_+.5)*dy)[None,:]; yb=I((k_*dy)[None,:],((k_+1)*dy)[None,:]); hy=dy/2
    U0=center_state(bx,c,dc); C={}; e={}
    for q,v in U0.items(): C[q],e[q]=split(v)
    # box of rates without and with the variation in y
    rt={}; rf={}
    for q in KEYS:
        r=rho[q]
        for v in PV: r=rsum(r,(np.abs(cp[v][q]),bx.col(v,1)))
        rt[q]=I(c[q])+pm(r); rf[q]=rt[q] if q=='qd' else I(c[q])+pm(rsum(r,(np.abs(dc[q]),hy)))
    k=coeffs(bx,rf,I(yc)); kc=coeffs(bx,rf,yb,True)                              # coefficients over the box, y in the whole cell
    # deviations of the state at y_i
    dU={v:response(bx,k,{q:I(cp[v][q]) for q in KEYS}) for v in PV}
    for q,w in k['eps'].items(): dU['eps'][q]=dU['eps'][q]+w
    tR={q:total(I(rho[q]),dy).h for q in RN}; hR={q:tuple(x.h for x in halves(I(rho[q]),None,dy)) for q in RN}
    dR=dict(P1=rsum((k['P1f'].mag(),tR['f']),(k['P1s'].mag(),tR['s'])),P0=rsum((k['P0f'].mag(),tR['f']),(k['P0s'].mag(),tR['s'])),a0=rsum((k['af'].mag(),tR['f']),((k['as']-k['a1']).mag(),hR['s'][0]),(k['as'].mag(),hR['s'][1])),
        g0=hR['dg'][0],Q0=tR['dg'],s0=hR['d0'][1],sm=rsum(hR['d0'][0],hR['ds'][1]),d0=rho['d0'],dm=rsum(rho['d0'],rho['ds']),qd=rho['qd'])
    R0={}; X0={}; R={}; X={}
    for q in U0: R0[q]=rsum(e[q],dR[q],*[(dU[v][q].mag(),bx.col(v,1)) for v in PV])*o; X0[q]=I(C[q])+pm(R0[q])
    # derivatives in y of the state inside a cell
    dP0,dP1=X0['P0'],X0['P1']; _,_,dA,dB,*_=statics(I(bx.col('eps',0))+pm(bx.col('eps',1)),yb)
    dY=dict(a0=(dP0*dB+dP1*dA)*kc['L']-kc['a1']*rf['s'],g0=rf['dg'],s0=rf['d0'],sm=rf['ds']-rf['d0'],d0=I(dc['d0']),dm=I(dc['ds'])-I(dc['d0']))
    for q in U0: R[q]=rsum(R0[q],(dY[q].mag(),hy)) if q in dY else R0[q]; X[q]=I(C[q])+pm(R[q])
    for q,g in (('J','a0'),('J','g0'),('K','a0'),('K','g0')):      # int_0^y f d sigma_0, f = alpha_0, gamma_0, alpha_0 sigma_0, gamma_0 sigma_0
        f0,fx,fy=X0[g],X[g],dY[g]; t=('T' if q=='J' else 'U')+g[0]; q+=g[0]
        if q[0]=='K': fy=dY[g]*X['s0']+X[g]*dY['s0']; f0=f0*X0['s0']; fx=fx*X['s0']
        J=fy*rt['d0']; ad=np.abs(dc['d0']); cell=f0*rt['d0']*dy+pm(rsum((split(J)[1],dy*dy/4),((I(fy.mag())*ad).h,dy*dy*dy/11))); hc=f0*rt['d0']*hy+pm(rsum((J.mag(),dy*dy/8),((I(f0.mag())*ad).h,dy*dy/8),((I(fy.mag())*ad).h,dy*dy*dy/23)))
        S=cum(cell); at=S[:,:-1]+hc; C[q],R0[q]=split(at); dY[q]=fx*rf['d0']; R[q]=rsum(R0[q],(dY[q].mag(),hy)); a,b=split(S[:,-1:]); C[t]=a*o; R0[t]=R[t]=b*o
        for w in (q,t): X[w]=I(C[w])+pm(R[w])
    for v in PV: C[v]=bx.col(v,0)*o; R[v]=bx.col(v,1)*o; X[v]=I(C[v])+pm(R[v])
    C['y']=yc*o; R['y']=hy*o; X['y']=I(yb.l*o,yb.h*o)
    kernel_errors(X,C,R,o)
    seed={q:I(np.eye(NV)[i][:,None,None]) for i,q in enumerate(VARS)}
    pc=program({q:I(C[q]) for q in VARS}); pd=program({q:D(X[q],seed[q]) for q in VARS})
    ok=np.all((pd['De'].v.l>0)&(pd['E0'].v.l>-1)&(pd['Em'].v.l>-1)&(X['P0'].l>0)&(X['P1'].l>0),-1)
    # value of qd: state at y=0
    C1={q:C[q][:,:1].copy() for q in VARS}; R1={q:R[q][:,:1].copy() for q in VARS}; Rk={q:R0[q][:,:1].copy() if q in R0 else R[q][:,:1].copy() for q in VARS}
    for q in ('a0','g0','Ja','Jg','Ka','Kg','y'): C1[q][:]=0; R1[q][:]=0; Rk[q][:]=0
    b0={'s0':-total(I(c['d0']),dy),'sm':-total(I(c['ds']),dy)}; T1={v:{'s0':-total(I(cp[v]['d0']),dy),'sm':-total(I(cp[v]['ds']),dy)} for v in PV}; ex={}
    for q,w in (('s0','d0'),('sm','ds')):
        C1[q],ex[q]=split(b0[q]); R1[q]=Rk[q]=rsum(ex[q],tR[w],*[(T1[v][q].mag(),bx.col(v,1)) for v in PV])
    X1={q:I(C1[q])+pm(R1[q]) for q in VARS}
    qc=program({q:I(C1[q]) for q in VARS},True); qg=program({q:D(X1[q],seed[q]) for q in VARS},True).g
    # residual and kernels
    KL={};KR={};LO={};rem={}
    for q in RN:
        g=pd[q].g; G=lambda v:I(np.broadcast_to(g.l[IX[v]],(B,N)),np.broadcast_to(g.h[IX[v]],(B,N)))
        kf=G('a0')*k['af']+G('P0')*k['P0f']+G('P1')*k['P1f']; ks=G('a0')*k['as']+G('P0')*k['P0s']+G('P1')*k['P1s']; Z=I(0*o)
        KL[q]=dict(s=ks-G('a0')*k['a1'],d0=-G('sm'),ds=Z,dg=G('g0')+G('Q0'),f=kf); KR[q]=dict(s=ks,d0=-G('s0'),ds=-G('sm'),dg=G('Q0'),f=kf); LO[q]=dict(d0=G('d0')-G('dm'),ds=G('dm'),qd=G('qd'))
        t=[(pc[q]-c[q]).mag(),((G('y')+lincomb(*[(G(u),dY[u]) for u in dY])-I(dc[q])).mag(),hy)]
        for v in PV: t.append(((G(v)+lincomb(*[(G(u),dU[v][u]) for u in U0])-I(cp[v][q])).mag(),bx.col(v,1)))
        t+=[(G(u).mag(),e[u]) for u in U0]+[(G(u).mag(),R0[u]) for u in ('Ja','Jg','Ka','Kg','Ta','Tg','Ua','Ug')]+[(G(u).mag(),R[u]) for u in EV]
        rem[q]=rsum(*t)
    G=lambda v:I(np.broadcast_to(qg.l[IX[v]],(B,1)),np.broadcast_to(qg.h[IX[v]],(B,1))); one=lambda z:I(z.l[:,:1],z.h[:,:1])
    Tq=dict(f=G('P0')*k['P0f']+G('P1')*k['P1f'],s=G('P0')*k['P0s']+G('P1')*k['P1s'],dg=G('Q0'),d0=-G('s0'),ds=-G('sm')); t=[(qc-c['qd']).mag(),(G('qd').mag(),rho['qd'])]
    for v in PV: t.append(((G(v)+lincomb(*[(G(u),one(dU[v][u])) for u in ('P0','P1','Q0','qd')],(G('s0'),T1[v]['s0']),(G('sm'),T1[v]['sm']))-I(cp[v]['qd'])).mag(),bx.col(v,1)))
    t+=[(G(u).mag(),e[u][:,:1]) for u in ('P0','P1','Q0','qd')]+[(G(u).mag(),ex[u]) for u in ex]+[(G(u).mag(),R0[u][:,:1]) for u in ('Ta','Tg','Ua','Ug')]+[(G(u).mag(),R[u][:,:1]) for u in EV]
    rem['qd']=rsum(*t); info=dict(ok=ok,X=X,pd=pd,pc=pc,qc=qc,KL=KL,KR=KR,LO=LO,Tq=Tq,dU=dU,rf=rf,k=k,Gp={q:pd[q].g for q in RN},qg=qg,rem=rem)
    if need=='linear': return info
    return image(bx,rho,rem,KL,KR,LO,Tq,Gam),info
def kernel_errors(X,C,R,o):
    """remainders of the kernel terms after the weights are replaced by linear functions"""
    A,B1,_,_,AI,BI,_,_=statics(X['eps'],X['y']); a1=X['P0']*(B1+1)+X['P1']*A; Q1=X['P0']*X['P1']+X['qd']; g1=X['Q0']*(B1+1)+Q1*A; eps=X['eps']; e316=I((eps.sq()*I(0.1875)).h)
    I0a=X['Ta']-X['Ja']+X['P0']*BI+X['P1']*AI; I0g=X['Tg']-X['Jg']+X['Q0']*BI+Q1*AI; neg=lambda *f: np.maximum(0,-np.min([np.min(u.l,-1) for u in f],0))[:,None]
    def osc0(f0,f1): return (I(np.maximum(np.maximum.accumulate(f0.h[:,::-1],1)[:,::-1],np.maximum.accumulate(f1.h,1)))-I(np.minimum(np.minimum.accumulate(f0.l[:,::-1],1)[:,::-1],np.minimum.accumulate(f1.l,1)))).h
    def oscm(f): return (I(np.maximum(np.maximum.accumulate(f.h,1),0))-I(np.minimum(np.minimum.accumulate(f.l,1),0))).h
    for j,p,q,Ga,Gg,na,nq,oa,og in (('m',X['sm'],X['s0'],X['Ja'],X['Jg'],neg(X['a0']),neg(X['g0']),oscm(X['a0']),oscm(X['g0'])),('0',X['s0'],X['y'],I0a,I0g,neg(X['a0'],a1),neg(X['g0'],g1),osc0(X['a0'],a1),osc0(X['g0'],g1))):
        l=q-p; x=(p+q)*0.5; L=I(l.h); op=eps*p+1; oq=eps*q+1; ox=eps*x+1
        if not (np.all(l.l>0) and np.all(op.l>0)): raise ZeroDivisionError
        cm=I((e316/op.sq()).h); ap=cm*L*L*0.5; T2=(eps*l/ox*0.5).sq(); th=((1+T2)/((1-T2).sq())-1-3*T2)/6; eL=(eps.sq()*I(0.1875)*l.sq()).h
        if not np.all(ap.h<.5): raise ZeroDivisionError
        for t,G,n,os_ in (('a',Ga,na,oa),('g',Gg,nq,og)):
            J=I((I(G.mag())+I(2*n)*L).h); K=I((I(os_)*L*0.25*eL).h); b=cm*cm*J*L*L/(1-ap)        # J >= int |G|
            for nm,r in (('w',e316*L*(I(th.mag())/ox.sq()*I(G.mag())+K/(op.sq()*op*ox))+b*L/6),('p',e316*K/(op.sq().sq())+b*0.5),('q',e316*K/(ox.sq().sq())+b*0.5)): C[nm+j+t]=0*o; R[nm+j+t]=np.maximum(r.h,0)*o; X[nm+j+t]=pm(R[nm+j+t])
def matrix(bx,KL,KR,LO,Tq,b):
    N=bx.N; n=len(RN)*N+1; M=np.zeros((n,n)); tri=np.tril(np.ones((N,N)),-1)+.5*np.eye(N); g=lambda x:mid(x)[b] if x.l.shape[0]>1 else mid(x)[0]
    for i,q in enumerate(RN):
        si=slice(i*N,(i+1)*N)
        for j,w in enumerate(RN): M[si,j*N:(j+1)*N]=(tri*g(KL[q][w])[:,None]+(1-tri)*g(KR[q][w])[:,None])*bx.dy
        M[si,n-1]=g(LO[q]['qd'])
    for j,w in enumerate(RN): M[n-1,j*N:(j+1)*N]=g(Tq[w])*bx.dy
    return M
def image(bx,rho,rem,KL,KR,LO,Tq,Gam):
    """bound for the preconditioned map: rem + (K-M)rho, then (1+|Gamma|), plus |M+Gamma M-Gamma| rho"""
    N,B,dy=bx.N,bx.B,bx.dy; r=dict(rem); Ml={}; dev=lambda z,m:(z-m).mag(); full=lambda z:np.broadcast_to(z,(B,z.shape[-1]))
    for q in RN:
        t=[r[q]]
        for w in RN:
            a,d=KL[q][w],KR[q][w]; am,dm=mid(a),mid(d); lo,hi=(x.h for x in halves(I(rho[w]),None,dy)); t+=[(dev(a,am),lo),(dev(d,dm),hi),((I(am)-I(dm)).mag(),rho[w]*(dy/2))]
        t+=[(LO[q][w].mag(),rho[w]) for w in ('d0','ds')]+[(dev(LO[q]['qd'],mid(LO[q]['qd'])),rho['qd'])]; r[q]=rsum(*t)
    r['qd']=rsum(r['qd'],*[(dev(Tq[w],mid(Tq[w])),total(I(rho[w]),dy).h) for w in RN])
    res={q:np.zeros_like(rho[q]) for q in KEYS}
    for b in range(B):
        M=matrix(bx,KL,KR,LO,Tq,b); G=Gam[b]; n=len(M); rv=np.concatenate([rho[q][b] for q in KEYS]); re=np.concatenate([full(r[q])[b] for q in KEYS]); aG=np.abs(G); aM=np.abs(M); g=(n+8)*2.0**-51
        Mr=aM@rv; Z=np.abs(M+G@M-G)@rv+g*(Mr+aG@Mr+aG@rv); o_=(re+aG@re+Z)*(1+g)
        for i,q in enumerate(RN): res[q][b]=o_[i*N:(i+1)*N]
        res['qd'][b]=o_[n-1]
    return res
def flat(d,b): return np.concatenate([np.broadcast_to(d[q],(d[q].shape[0],d[q].shape[1]))[b] for q in KEYS])
def unflat(V,N): return {**{q:V[:,i*N:(i+1)*N] for i,q in enumerate(RN)},'qd':V[:,-1:]}
def slopes(c,dy): return {q:np.gradient(c[q],dy,axis=1,edge_order=2) for q in RN}
def prepare(bx,c):
    """floating point: center rates, their change with the parameters, and the matrix Gamma"""
    N,B=bx.N,bx.B; z={q:np.zeros_like(c[q]) for q in KEYS}; cp={v:z for v in PV}; nul=np.zeros(B); b0=Box(bx.p['eps'][0],nul,bx.p['m'][0],nul,bx.p['F2'][0],nul,N); Gam=[None]*B
    for it in range(9):
        dc=slopes(c,bx.dy); inf=step(b0,c,dc,cp,z,need='linear')
        if it<3:
            for b in range(B): M=matrix(b0,inf['KL'],inf['KR'],inf['LO'],inf['Tq'],b); n=len(M); Gam[b]=np.linalg.solve((np.eye(n)-M).T,M.T).T
        new={q:mid(inf['pc'][q]) for q in RN}; new['qd']=mid(inf['qc']); d=np.array([flat(new,b)-flat(c,b) for b in range(B)]); d=np.array([d[b]+Gam[b]@d[b] for b in range(B)]); c={q:c[q]+v for q,v in unflat(d,N).items()}
        if not np.abs(d).max()<9: raise ZeroDivisionError
        if np.abs(d).max()<1e-12: break
    cp={}
    for v in PV:
        r={}
        for q in RN:
            g=inf['Gp'][q]; G=lambda u:np.broadcast_to(mid(g)[IX[u]],(B,N)); t=G(v).copy()
            if v=='eps': t=t+sum(G(u)*mid(w) for u,w in inf['k']['eps'].items())
            r[q]=t
        g=inf['qg']; G=lambda u:np.broadcast_to(mid(g)[IX[u]],(B,1)); r['qd']=G(v)+(sum(G(u)*mid(inf['k']['eps'][u]) for u in ('P0','P1')) if v=='eps' else 0)
        cp[v]=unflat(np.array([flat(r,b)+Gam[b]@flat(r,b) for b in range(B)]),N)
    return c,slopes(c,bx.dy),cp,Gam
def guess(bx):
    """the explicit solution for eps = 0"""
    y=(np.arange(bx.N)+.5)*bx.dy; s1=2/(np.e-1); L=np.log(1+y/s1); a0=(y+s1)*L-y; m=bx.p['m'][0][:,None]; o=np.ones((bx.B,bx.N)); d0=1-2*m+2*m*L
    return dict(s=0*o,d0=d0,ds=d0+1-2*m,dg=(s1-(1-L)*(a0+y+s1))*o,f=0*o,qd=np.zeros((bx.B,1)))
def boxes(l,N):                                       # l: list of (el,eh,ml,mh,Fl,Fh)
    a=np.array(l,float); c=[(a[:,2*i]+a[:,2*i+1])/2 for i in range(3)]; r=[np.maximum(a[:,2*i+1]-c[i],c[i]-a[:,2*i])*(1+1e-12)+1e-15 for i in range(3)]
    return Box(c[0],r[0],c[1],r[1],c[2],r[2],N)

# ---------------------------------------------------------------- 5. search (floating point) and proof (outward rounding) for one parameter box
def find(l,N,it=16,infl=1.04):
    """floating point: centers and radii such that the box of rates is mapped into itself; None if the search fails"""
    try:
        bx=boxes(l,N); c,dc,cp,Gam=prepare(bx,guess(bx)); rho={q:np.full_like(v,1e-6) for q,v in c.items()}
        for k in range(it):
            n,inf=step(bx,c,dc,cp,rho,Gam)
            if all(np.all(n[q]<=rho[q]*(1-1e-9)) for q in KEYS) and inf['ok'].all(): return bx,c,dc,cp,Gam,rho
            rho={q:np.where(n[q]<=rho[q]*(1-1e-9),rho[q],n[q]*infl+1e-9) for q in KEYS}
            if not max(rho[q].max() for q in KEYS)<2: return None
    except ZeroDivisionError: pass
    return None
def prove(dat):
    """outward rounding: the inclusion and all side conditions.  Returns (True/False, table of bounds)"""
    RND[0]=True
    try:
        bx,c,dc,cp,Gam,rho=dat; n,inf=step(bx,c,dc,cp,rho,Gam); X=inf['X']; rf=inf['rf']; e=X['eps'][:,:1]; m=X['m'][:,:1]; P0,P1,Q0,qd=(X[q][:,:1] for q in ('P0','P1','Q0','qd'))
        good=inf['ok'].all() and all(np.all(n[q]<=rho[q]) and np.all(inf['rem'][q]>0) and np.all(rho[q]>0) for q in KEYS)          # inclusion
        lin=max(rsum(inf['LO'][q]['d0'].mag(),inf['LO'][q]['ds'].mag()).max() for q in ('d0','ds')); d0=rf['d0']; dm=rf['ds']-rf['d0']
        lm=X['s0']-X['sm']; l0=X['y']-X['s0']; a=P1+e*P0*0.5; b=P0*P1+qd+e*Q0*0.5                       # (exterior tide) = 1-(1-phi)m(a+phi eps m b), phi=+-F
        c1=min((1-2*m*a).l.min(),(1-m*a-e*m*m*b*0.25).l.min()); sl=max(((1-d0)/(1+d0)).mag().max(),((d0-dm)/(d0+dm)).mag().max())
        w=(1+(X['s0'][:,:1]+X['sm'][:,:1])*(-0.5)).h.max()
        good=good and lin<1 and d0.l.min()>0 and dm.l.min()>0 and lm.l.min()>0 and l0.l.min()>0 and b.l.min()>0 and c1>0 and sl<1
        Ds=inf['pd']; ro=lambda z,u:(getattr(z,u).min() if u=='l' else getattr(z,u).max())
        tab=dict(P0_lo=ro(P0,'l'),P0_hi=ro(P0,'h'),P1_lo=ro(P1,'l'),P1_hi=ro(P1,'h'),Q0_lo=ro(Q0,'l'),Q0_hi=ro(Q0,'h'),qd_lo=ro(qd,'l'),qd_hi=ro(qd,'h'),D_lo=ro(Ds['De'].v,'l'),E_lo=1+min(ro(Ds['E0'].v,'l'),ro(Ds['Em'].v,'l')),E_hi=1+max(ro(Ds['E0'].v,'h'),ro(Ds['Em'].v,'h')),
            Gam_hi=max(np.abs(G).sum(1).max() for G in Gam),ker_hi=max(X[v].h.max() for v in EV),w_lo=(1+(X['s0'][:,:1]+X['sm'][:,:1])*(-0.5)).l.min(),**{'rad_%s_hi'%q:rho[q].max() for q in KEYS})
        return bool(good),dict(tab,lin=lin,sig=min(d0.l.min(),dm.l.min()),slope=sl,width=w,c1=c1,depth=min(lm.l.min(),l0.l.min())/2,rad=max(rho[q].max() for q in KEYS))
    except ZeroDivisionError: return False,None
    finally: RND[0]=False
def job(a):
    d=find([a[:6]],a[6]); return (a,)+(prove(d) if d else (False,None))

# ---------------------------------------------------------------- 6. the tiles
TB=[.1,.10632,.11205,.11802,.123,.12818,.1325,.137,.14,.14358,.1467,.14995,.15266,.15491,.15726,.15922,.16085,.16255,.16397,.16544,1/6]   # H/h = 3, F = 1/2
TA=[                                                  # eps from, to, cells, break points of m (H/h from 1 to 10), 0 <= F^2 <= 1
    (0,0.01,64,"0 0.0435 0.1066 0.1981 0.2939 0.3555 0.3952 0.4238 0.4427 0.45"),
    (0.01,0.02,64,"0 0.0435 0.1066 0.1981 0.2939 0.3555 0.3952 0.4238 0.4399 0.45"),
    (0.02,0.03,64,"0 0.0435 0.1066 0.1981 0.2939 0.3555 0.3952 0.4195 0.4382 0.45"),
    (0.03,0.0375,64,"0 0.0435 0.1066 0.1981 0.2939 0.3555 0.3952 0.4238 0.4399 0.45"),
    (0.0375,0.045,64,"0 0.0435 0.1066 0.1727 0.2419 0.3035 0.3584 0.3937 0.4204 0.4359 0.4479 0.45"),
    (0.045,0.0515,64,"0 0.0435 0.1066 0.1628 0.2216 0.274 0.3207 0.3696 0.4066 0.4293 0.4443 0.45"),
    (0.0515,0.0575,64,"0 0.0435 0.0971 0.1448 0.1873 0.2318 0.2715 0.313 0.35 0.3829 0.4122 0.4319 0.445 0.45"),
    (0.0575,0.063,128,"0 0.0435 0.1066 0.1628 0.2216 0.274 0.3207 0.3622 0.4057 0.4329 0.45"),
    (0.063,0.068,128,"0 0.0435 0.0971 0.1533 0.2033 0.2478 0.2945 0.336 0.3795 0.4124 0.4355 0.45"),
    (0.068,0.073,128,"0 0.0435 0.0891 0.1297 0.1722 0.2167 0.2564 0.2917 0.3287 0.3616 0.3909 0.4216 0.4421 0.45"),
    (0.073,0.0775,128,"0 0.0435 0.0822 0.1228 0.1653 0.2032 0.2429 0.2782 0.3096 0.3425 0.3718 0.3979 0.4212 0.442 0.45"),
    (0.0775,0.082,128,"0 0.037 0.0699 0.1044 0.1405 0.1727 0.2064 0.2364 0.2678 0.2958 0.3207 0.3468 0.3666 0.3873 0.4057 0.4221 0.4367 0.45"),
    (0.082,0.086,128,"0 0.0314 0.0643 0.0988 0.1295 0.1617 0.1954 0.2254 0.2521 0.2801 0.305 0.3272 0.3505 0.3712 0.3896 0.4089 0.4261 0.4408 0.45"),
    (0.086,0.09,128,"0 0.0267 0.0547 0.084 0.1101 0.1375 0.1662 0.1917 0.2184 0.2422 0.2634 0.2823 0.3021 0.3197 0.3381 0.3545 0.3717 0.3847 0.3983 0.4126 0.4253 0.4366 0.4448 0.45"),
    (0.09,0.0935,128,"0 0.0267 0.0547 0.084 0.1101 0.1375 0.1662 0.1917 0.2144 0.2382 0.2594 0.2816 0.3014 0.319 0.3374 0.3538 0.3684 0.3837 0.3973 0.4095 0.4222 0.4335 0.4421 0.45"),
    (0.0935,0.097,128,"0 0.0227 0.0465 0.0714 0.0936 0.1168 0.1412 0.1629 0.1822 0.2024 0.2236 0.2425 0.2623 0.2799 0.2983 0.3147 0.3293 0.3423 0.3559 0.3681 0.3789 0.3902 0.4003 0.4093 0.4187 0.4271 0.4346 0.4403 0.4462 0.45"),
    (0.097,0.1,128,"0 0.0227 0.0465 0.0714 0.0936 0.1168 0.1412 0.1629 0.1856 0.2058 0.227 0.2459 0.2657 0.2833 0.299 0.3154 0.33 0.343 0.3546 0.3668 0.3776 0.3889 0.399 0.408 0.4174 0.4258 0.4321 0.4387 0.4446 0.45"),]
def tiles():
    A=[]
    for e0,e1,N,s in TA: b=[float(x) for x in s.split()]; A+=[(e0,e1,b[i],b[i+1],0.,1.,N) for i in range(len(b)-1)]
    return A,[(a,b,.33333333333,.33333333334,.25,.25,256) for a,b in zip(TB[:-1],TB[1:])]
def covers(A,B):
    """the tiles cover [0,1/10]x[0,0.45]x[0,1] and [1/10,1/6]x{1/3}x{1/4}"""
    # the float 1/6 is a little smaller than the real number; boxes() makes each tile larger by the factor 1+1e-12, so the end point is covered
    st=sorted(set(a[:2] for a in A)); ok=st[0][0]==0 and st[-1][1]>=.1 and all(x[1]==y[0] for x,y in zip(st[:-1],st[1:]))
    for s in st:
        r=sorted(a[2:6] for a in A if a[:2]==s); ok=ok and r[0][0]==0 and r[-1][1]>=.45 and all(x[1]==y[0] for x,y in zip(r[:-1],r[1:])) and all(x[2]==0 and x[3]==1 for x in r)
    B=sorted(B); return ok and all(b[2]<=.3333333333333333 and b[3]>.33333333333333337 and b[4]==b[5]==.25 for b in B) and B[0][0]<=.1 and B[-1][1]>=1/6 and all(x[1]==y[0] for x,y in zip(B[:-1],B[1:]))
# ---------------------------------------------------------------- 7. tests (floating point)
def test_intervals():
    import mpmath as mp
    mp.mp.dps=40; rng=np.random.default_rng(1); bad=0; RND[0]=True
    try:
        for f,g,lo,hi in ((lambda x,y:x*y,lambda x,y:x*y,-2,2),(lambda x,y:x/y,lambda x,y:x/y,.1,3),(lambda x,y:(x-y).sq()+x,lambda x,y:(x-y)**2+x,-2,2),(lambda x,y:(x*y).sqrt(),lambda x,y:mp.sqrt(x*y),.1,3),(lambda x,y:ln(x)-y,lambda x,y:mp.log(x)-y,.5,8),(lambda x,y:exps(x)*y,lambda x,y:mp.exp(x)*y,-.5,.5)):
            a=rng.uniform(lo,hi,(2,300)); b=rng.uniform(lo,hi,(2,300)); X=I(a.min(0),a.max(0)); Y=I(b.min(0),b.max(0)); r=f(X,Y)
            for t in (0.,.3,1.):
                for i in range(300):
                    x=mp.mpf(X.l[i])*(1-mp.mpf(t))+mp.mpf(X.h[i])*mp.mpf(t); y=mp.mpf(Y.l[i])*mp.mpf(t)+mp.mpf(Y.h[i])*(1-mp.mpf(t)); v=g(x,y); bad+=not (mp.mpf(r.l[i])<=v<=mp.mpf(r.h[i]))
        g=I(rng.uniform(-1,1,(1,500))); S=cum(g); ex=mp.mpf(0)
        for i in range(500): ex+=mp.mpf(g.l[0,i]); bad+=not (mp.mpf(S.l[0,i+1])<=ex<=mp.mpf(S.h[0,i+1]))
        bad+=not (mp.mpf(float(E1.l))<=mp.e<=mp.mpf(float(E1.h)))
    finally: RND[0]=False
    return bad==0
def test_identities():
    import sympy as sp
    a0,a1,d1,g1,P0,P1,Q0,qd,r0,rm,S,dA,dB,B1,A=sp.symbols('a0 a1 d1 g1 P0 P1 Q0 qd r0 rm S dA dB B1 A'); a1v=P0*(B1+1)+P1*A; c1=a1v-P0; d=P0*dB+P1*dA; g=Q0*dB+(P0*P1+qd)*dA; De=a1v+r0-rm; q0=(P0**2-Q0)*dB-qd*dA
    da=((a0+a1v+r0)*d-g-S)/De; da2=(d*(a0+c1)+r0*d+q0-S)/De; s=(d*(r0*(a0-P0)-rm*(a0+c1))+a1v*(S-q0))/(De*a1v**2)
    ok=sp.simplify(da-da2)==0 and sp.simplify(a1v*(d/a1v-P0*d/a1v**2-s)+a0*d/a1v-da)==0      # (alpha_0/alpha_1)' = alpha_1'/alpha_1 - P0 alpha_1'/alpha_1^2 - s
    # (4) -> (10), (11), and (11) for F and -F -> (A), (B)
    x,e_,t_,F,sg,m_=sp.symbols('x e t F s m'); w_=sp.sqrt(1+e_*x); v=sp.Function('v')(x,t_); r_=(1+e_*x)/e_; P=r_+(1-sg*F)*v/w_
    ok=ok and sp.simplify((sp.diff(P,t_,2)-sp.diff(P,x,2)-sp.diff(P,x)/r_+P/r_**2)*w_/(1-sg*F)-(sp.diff(v,t_,2)-sp.diff(v,x,2)+sp.Rational(3,4)*e_**2/w_**4*v))==0
    ok=ok and sp.simplify((sp.diff(P,x)-sg*F*P/r_)*w_/(1-sg*F)-(w_+sp.diff(v,x)-e_*(sp.Rational(1,2)+sg*F)/w_**2*v))==0
    al,ax,at,ga,gx,gt,mu,w=sp.symbols('al ax at ga gx gt mu w'); bc=lambda z: (lambda V,Vx,Vt: Vt+(w+Vx-e_*(sp.Rational(1,2)+z*F)/w**2*V)*mu)(-m_*al-z*e_*F*m_**2*ga,-m_*ax-z*e_*F*m_**2*gx,-m_*at-z*e_*F*m_**2*gt)
    ok=ok and sp.simplify((bc(1)+bc(-1))/2-(-m_*(at+mu*ax)+mu*(w+e_*m_/w**2*(al/2+e_*F**2*m_*ga))))==0 and sp.simplify((bc(1)-bc(-1))/(2*e_*F)/m_**2-(-(gt+mu*gx)+mu/m_*(al+e_*m_*ga/2)/w**2))==0
    y,e=sp.symbols('y e',positive=True); O=sp.sqrt(1+e*y); Af=(O**3-1/O)/(2*e); Bf=(O**3+3/O)/4; stat=lambda u: sp.simplify(sp.diff(u,y,2)-sp.Rational(3,4)*e**2*u/O**4)==0
    ok=ok and stat(Af) and stat(Bf) and Af.subs(y,0)==0 and sp.diff(Af,y).subs(y,0)==1 and Bf.subs(y,0)==1 and sp.diff(Bf,y).subs(y,0)==0
    ex=statics(I(.13),I(1.7)); sub={e:sp.Rational(13,100),y:sp.Rational(17,10)}; t=sp.symbols('t',positive=True)
    for v,w in zip(ex,(Af,Bf-1,sp.diff(Af,y),sp.diff(Bf,y),sp.integrate(sp.expand(Af.subs(y,t)),(t,0,y)),sp.integrate(sp.expand(Bf.subs(y,t)),(t,0,y)),None,None)):
        if w is not None: ok=ok and abs(float(w.subs(sub).evalf(30))-float(v.l))<1e-12
    from scipy.integrate import quad
    for v,w in zip(ex[6:],(Af,Bf)): h=sp.lambdify(y,w.subs(e,.13)*y); ok=ok and abs(quad(h,0,1.7,epsabs=1e-13)[0]-float(v.l))<1e-11
    return bool(ok)
def test_kernel():
    """main part and remainder of the kernel terms against a direct solution of v_pq = c v/4"""
    n=1200; ok=True; worst=0; rng=np.random.default_rng(2)
    for eps,p,q in ((1/6,-2.,-.9),(1/6,-1.4,.3),(.1,-.6,1.4)):
        k=rng.uniform(.5,2); G=lambda t:np.where(t>p+.2,(t-p-.2)**2*k/2+(t-p-.2)*.3,0.); h=(q-p)/n; t=p+h*(np.arange(n)+.5); g=G(t); I0=g.sum()*h; K0=(g*t).sum()*h; c=lambda x:.1875*eps**2/(1+eps*x)**2
        V=np.add.outer(g,g); C=c(np.add.outer(t,t)/2); tri=np.triu(np.ones((n,n)),1)+.5*np.eye(n); v=V.copy()
        for _ in range(4): W=np.cumsum((C*v*tri)[::-1],0)[::-1]; v=V-np.cumsum(W,1)*h*h
        Gp,Gq=G(np.array([p,q])); wp=(c((p+t)/2)*v[0]).sum()*h+0*Gp; wq=(c((q+t)/2)*v[:,-1]).sum()*h; w=v[0,-1]-V[0,-1]
        x=(p+q)/2; l=q-p; op,ox,oq=1+eps*p,1+eps*x,1+eps*q; e3=.1875*eps**2; M=K0-x*I0; u2=(eps*l/ox/2)**2; mp_,mq=1/op/ox,1/oq/ox
        P=e3*(mp_*(Gp*l+I0)-eps/2*mp_*(1/op+1/ox)*M); Q=e3*(mq*(Gq*l+I0)-eps/2*mq*(1/oq+1/ox)*M); w_=-e3*l*((1+u2/2)/ox**2*I0-eps*mp_/oq*M)
        cm=e3/op**2; ap=cm*l*l/2; osc=Gq; eL=e3*l*l; b=cm**2*I0*l*l/(1-ap); th=((1+u2)/(1-u2)**2-1-3*u2)/6; T=osc*l/4*eL
        for d,r in ((wp-P,e3*T/op**4+b/2),(wq-Q,e3*T/ox**4+b/2),(w-w_,e3*l*(th/ox**2*I0+T/(op**3*ox))+b*l/6)): worst=max(worst,abs(d)/r); ok=ok and abs(d)<=r+3e-6
    return ok,worst
def test_bounds(l,N,seed=0,trials=6,S=8):
    """evaluate the map at random points of the box, on a finer grid, and compare with the bound without preconditioner"""
    d=find([l],N); bx,c,dc,cp,Gam,rho=d; rng=np.random.default_rng(seed); _,inf=step(bx,c,dc,cp,rho,Gam); n=len(RN)*N+1; bound=image(bx,rho,inf['rem'],inf['KL'],inf['KR'],inf['LO'],inf['Tq'],[np.zeros((n,n))]); dy=bx.dy; h=dy/S; off=(np.arange(S)+.5)*h-dy/2; worst=0
    for t in range(trials):
        dp={v:bx.p[v][1][0]*rng.choice([-1,1]) for v in PV}; par={v:bx.p[v][0][0]+dp[v] for v in PV}; cen=lambda q:c[q][0]+sum(cp[v][q][0]*dp[v] for v in PV); r={}
        for q in RN: sg=rng.choice([-1,1]) if t%2 else rng.choice([-1,1],N); r[q]=(cen(q)+sg*rho[q][0])[:,None]+dc[q][0][:,None]*off[None,:]; r[q]=r[q].ravel()
        qd=cen('qd')[0]+rng.choice([-1,1])*rho['qd'][0,0]; y=(np.arange(N*S)+.5)*h; H=lambda f:np.cumsum(f)*h-f*h/2; H2=lambda f:f.sum()*h-H(f); e=par['eps']
        st=lambda y:[x.l for x in statics(I(e),I(y))]; A2,B2=st(2.)[:2]; A,B1=st(y)[:2]; V=A2/(np.exp(1+r['s'].sum()*h)-1-B2); P1=(2-r['f'].sum()*h)/(A2+B2*V); P0=P1*V; a1=P0*(1+B1)+P1*A
        U=dict(a0=a1*(np.log(a1/P0)-1+P0/a1-H(r['s'])),g0=H(r['dg']),s0=-H2(r['d0']),sm=-r['d0'].sum()*h-H2(r['ds']-r['d0']),d0=r['d0'],dm=r['ds']-r['d0'],P0=P0,P1=P1,Q0=r['dg'].sum()*h,qd=qd,y=y,**par)
        for a in 'ag': f=U[a+'0']*U['d0']; U['J'+a]=H(f); U['T'+a]=f.sum()*h; f=f*U['s0']; U['K'+a]=H(f); U['U'+a]=f.sum()*h
        for v in EV: U[v]=0.
        o=program({q:I(U[q]*np.ones_like(y)) for q in VARS})
        for q in RN: z=o[q].l.reshape(N,S)-cen(q)[:,None]-dc[q][0][:,None]*off[None,:]; worst=max(worst,(np.abs(z).max(1)/bound[q][0]).max())
        U0=dict(U); U0.update(a0=0.,g0=0.,Ja=0.,Jg=0.,Ka=0.,Kg=0.,y=0.,s0=-r['d0'].sum()*h,sm=-r['ds'].sum()*h,d0=0.,dm=0.); worst=max(worst,abs(float(program({q:I(U0[q]) for q in VARS},True).l)-cen('qd')[0])/bound['qd'][0,0])
    return worst
def refine(bx,c,Gam,n=1600,its=4):
    """floating point: replace the zero kernel remainders by the values from a direct solution of v_pq = c v/4 on a grid, and iterate"""
    from scipy.interpolate import CubicSpline; from scipy.ndimage import map_coordinates
    e,m,N,dy=bx.p['eps'][0][0],bx.p['m'][0][0],bx.N,bx.dy; y=(np.arange(N)+.5)*dy; b0=bx; z={q:np.zeros_like(c[q]) for q in KEYS}
    for it in range(its):
        dc=slopes(c,dy); U={q:mid(v)[0] for q,v in center_state(bx,c,dc).items()}; y0=-c['d0'][0].sum()*dy; sm0=y0-2+4*m; P0,P1,Q0=U['P0'][0],U['P1'][0],U['Q0'][0]; Q1=P0*P1+U['qd'][0]; t=np.linspace(sm0-.05,2,n+1); h=t[1]-t[0]
        stt=[x.l for x in statics(I(e),I(np.maximum(t,0)))]; ev={}; tri=np.triu(np.ones((n+1,n+1))); C=.1875*e*e/(1+e*np.add.outer(t,t)/2)**2*tri
        co=np.array([np.r_[(U['sm']-t[0])/h,(U['s0']-t[0])/h,(y0-t[0])/h],np.r_[(U['s0']-t[0])/h,(y-t[0])/h,(0-t[0])/h]])
        for a,f0,k0,k1 in (('a',U['a0'],P0,P1),('g',U['g0'],Q0,Q1)):
            sp=CubicSpline(np.r_[y0,U['s0'],0],np.r_[0,f0,k0]); G=np.where(t<y0,0,np.where(t<0,sp(np.clip(t,y0,0)),k0*(1+stt[1])+k1*stt[0])); V=np.add.outer(G,G); v=V*tri
            for _ in range(4):
                f=C*v; r=np.cumsum(f,1); wp=(r-f/2-np.diag(f)[:,None]/2)*h*tri; g_=wp[::-1]; r=np.cumsum(g_,0); w=-((r-g_/2)[::-1])*h*tri; v=V*tri+w
            f=C*v; r=np.cumsum(f[::-1],0)[::-1]; wq=(r-f/2-np.diag(f)[None,:]/2)*h*tri
            for nm,F in (('w',w),('p',wp),('q',wq)): r=map_coordinates(F,co,order=3); ev[nm+'m'+a]=r[:N]; ev[nm+'0'+a]=r[N:2*N]; ev[nm+'z'+a]=r[-1]
        z0=lambda x:np.asarray(x,float)[None,:]*np.ones((1,N)); J={}
        for a in 'ag': f=U[a+'0']*c['d0'][0]; J['J'+a]=np.cumsum(f)*dy-f*dy/2; J['T'+a]=f.sum()*dy; f=f*U['s0']; J['K'+a]=np.cumsum(f)*dy-f*dy/2; J['U'+a]=f.sum()*dy
        u=dict(U,y=y,eps=e,m=m,F2=bx.p['F2'][0][0],**J); u={k:u[k]*np.ones(N) for k in SV+PV+('y',)}; u0=dict(u); u0.update({k:0*y for k in ('a0','g0','Ja','Jg','Ka','Kg','y')}); u0['s0']=y0+0*y; u0['sm']=y0-c['ds'][0].sum()*dy+c['d0'][0].sum()*dy+0*y
        # the direct values enter through the differences to the main parts of program()
        def ker(uu,j,zz):
            A,B1,_,_,AI,BI,AK,BK=[x.l for x in statics(I(e),I(uu['y']))]; out_={}
            for a,(k0,k1) in (('a',(P0,P1)),('g',(Q0,Q1))):
                p_,q_,Gp,Gq,Ia,Ma=(uu['sm'],uu['s0'],0*y,uu[a+'0'],uu['J'+a],uu['K'+a]) if j=='m' else (uu['s0'],uu['y'],uu[a+'0'],k0*(1+B1)+k1*A,uu['T'+a]-uu['J'+a]+k0*BI+k1*AI,uu['U'+a]-uu['K'+a]+k0*BK+k1*AK)
                x=(p_+q_)/2; l=q_-p_; op,ox,oq=1+e*p_,1+e*x,1+e*q_; e3=.1875*e*e; M=Ma-x*Ia; mp_,mq=1/op/ox,1/oq/ox; src=zz if zz else j
                out_['w'+j+a]=ev['w'+src+a]+e3*l*((1+(e*l/ox/2)**2/2)/ox**2*Ia-e*mp_/oq*M); out_['p'+j+a]=ev['p'+src+a]-e3*(mp_*(Gp*l+Ia)-e/2*mp_*(1/op+1/ox)*M); out_['q'+j+a]=ev['q'+src+a]-e3*(mq*(Gq*l+Ia)-e/2*mq*(1/oq+1/ox)*M)
            return out_
        o=program({k:I(v[None,:]*np.ones((1,N))) for k,v in dict(u,**ker(u,'m',''),**ker(u,'0','')).items()}); o0=program({k:I(v[None,:]*np.ones((1,N))) for k,v in dict(u0,**{k:0*y for k in EV if k[1]=='m'},**ker(u0,'0','z')).items()},True)
        d=np.concatenate([(o[q].l-c[q])[0] for q in RN]+[[o0.l[0,0]-c['qd'][0,0]]]); d=d+Gam[0]@d; c={q:c[q]+v for q,v in unflat(d[None,:],N).items()}
    return c,slopes(c,dy),np.abs(d).max()
def test_wave(a):
    """independent solver of the wave equation (march.py in the parent folder): wave amplitude beyond the flank, both circular tides"""
    sys.dont_write_bytecode=True; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
    from march import march,modes; from scipy.interpolate import CubicHermiteSpline
    R,m,F,Fw,ex=a; N=128; bx=boxes([(1/R,1/R,m,m,F*F,F*F)],N); c,dc,_,Gam=prepare(bx,guess(bx)); c,dc=refine(bx,c,Gam)[:2] if ex else (c,dc); U=center_state(bx,c,dc); s0,sm,d0,dm=(mid(U[q])[0] for q in ('s0','sm','d0','dm')); y=(np.arange(N)+.5)*bx.dy; y0=-c['d0'][0].sum()*bx.dy; k=1.5*d0[0]-.5*d0[1]
    x=np.r_[y0-1+2*m,(sm+s0)/2,y0/2,(s0+y)/2,1.]; t=np.r_[-1+2*m,(sm-s0)/2,y0/2,(s0-y)/2,-1.]; sl=np.r_[0,(dm-d0)/(dm+d0),(k-1)/(k+1),(d0-1)/(d0+1),0]; bed=CubicHermiteSpline(x,-t,-sl); st=16000; xx=np.linspace(x[0],x[-1],2*st+1); D_,S_=bed(xx),bed(xx,1); u=(xx-xx[0])/(xx[-1]-xx[0]); dep=2*m*(3*u**2-2*u**3)+1-2*m; res=[]
    for d,g,f in ((D_,S_,F),(D_,S_,Fw),(dep,np.gradient(dep,xx),F)): P,A,B,z=march((np.c_[d,d],np.c_[g,g]),R+x[0],R+1,np.array([1.,-1.]),f,72,st); a_,da=modes(P,A,z,8); res.append(max(abs(a_[:,1:]).max(),abs(da[:,1:]).max()))
    return a,res
# ---------------------------------------------------------------- 8. main
def report(name,ok,text=''): print(('PASS ' if ok else 'FAIL ')+name+(': '+text if text else ''),flush=True); return ok
def run(name,todo,pool):
    """prove all tiles; a tile that fails is cut in two (at most four times)"""
    done=[]; t=time.time(); n0=len(todo)
    for lev in range(5):
        r=pool.map(job,todo,chunksize=2); done+=[(a,b) for a,g,b in r if g]; bad=[a for a,g,b in r if not g]; todo=[]
        for a in bad: w=[(a[1]-a[0])/.004,(a[3]-a[2])/.03,(a[5]-a[4])/2]; i=int(np.argmax(w)); x=(a[2*i]+a[2*i+1])/2; todo+=[a[:2*i+1]+(x,)+a[2*i+2:],a[:2*i]+(x,)+a[2*i+1:]]
        if not todo: break
    ex={k:(min if k in ('sig','c1','depth') or k.endswith('_lo') else max)(d[1][k] for d in done) for k in done[0][1]}
    ok=not todo; report(name,ok,'PROOF, %d tiles (%d planned), %.0f s'%(len(done),n0,time.time()-t)); 
    dg=lambda k: 1 if k=='ker_hi' else 2 if k=='Gam_hi' else 4 if k.startswith(('rad','qd')) else 3          # printed values are rounded outward
    def out(k,v):
        q=10.**(dg(k) if k!='ker_hi' else 6); return (np.floor if k in ('sig','c1','depth') or k.endswith('_lo') else np.ceil)(v*q)/q
    ex={k:float(out(k,v)) for k,v in ex.items()}
    print('     smallest derivative of sigma %(sig).3f, largest slope %(slope).3f, flank width %(w_lo).3f..%(width).3f H, smallest exterior tide factor %(c1).3f,\n     smallest flank depth %(depth).3f H, pointwise system %(lin).3f, P0 %(P0_lo).3f..%(P0_hi).3f, P1 %(P1_lo).3f..%(P1_hi).3f, Q0 %(Q0_lo).3f..%(Q0_hi).3f, q %(qd_lo).4f..%(qd_hi).4f,\n     D >= %(D_lo).3f, E %(E_lo).3f..%(E_hi).3f, norm of Gamma %(Gam_hi).2f, kernel remainders <= %(ker_hi).1e,\n     radii s %(rad_s_hi).4f, sigma_0\' %(rad_d0_hi).4f, sigma_0\'+sigma_-\' %(rad_ds_hi).4f, gamma_0\' %(rad_dg_hi).4f, f %(rad_f_hi).4f, q %(rad_qd_hi).4f'%ex); return ok
if __name__=='__main__':
    t0=time.time(); np.seterr(all='ignore'); A,B=tiles(); al=[]
    al.append(report('interval arithmetic',test_intervals(),'TEST against 40-digit arithmetic')); al.append(report('identities: equations (4) to (B), state map, static fields',test_identities(),'TEST, symbolic')); k=test_kernel(); al.append(report('kernel terms',k[0],'TEST, largest (error)/(bound) %.2f'%k[1]))
    w=[test_bounds(*z) for z in (((.095,.0965,.32,.333,0.,1.),128),((.02,.03,.1066,.1981,0.,1.),64),((.1655,1/6,1/3,1/3,.25,.25),256))]; al.append(report('bound of the map',max(w)<1,'TEST, largest (value)/(bound) at random points %s'%' '.join('%.2f'%x for x in w)))
    d=find([(1/6,1/6,1/3,1/3,.25,.25)],256); r=refine(d[0],d[1],d[4])[0]; r=max((np.abs(r[q]-d[1][q])/d[5][q]).max() for q in KEYS); al.append(report('refined solution lies in the box',r<1,'TEST, R=6, largest (distance)/(radius) %.2f'%r))
    al.append(report('tiles cover the parameter sets',covers(A,B),'PROOF'))
    with Pool(3) as pool:
        W=pool.map(test_wave,[(6.,1/3,.5,.6,1),(6.,1/3,.5,.6,0),(12.,1/3,.5,.6,1),(10.,.45,.5,.6,1),(10.,.1,.9,.5,1)],chunksize=1)
        for a,r in W: al.append(report('wave field R=%g H/h=%.3g F=%g, %s'%(a[0],1/(1-2*a[1]),a[2],'kernel solved on a grid' if a[4] else 'kernel remainders set to zero'),r[0]<((3e-7 if a[0]==6 else 5e-6) if a[4] else 5e-5),'TEST, largest wave amplitude/H %.1e; same seabed with F=%g %.1e; smooth flank %.1e'%(r[0],a[3],r[1],r[2])))
        al.append(run('Theorem A, eps in [0,1/10], 1 <= H/h <= 10, |F| <= 1',A,pool)); al.append(run('Theorem B, eps in [1/10,1/6], H/h = 3, |F| = 1/2',B,pool))
    print(('ALL PASS' if all(al) else 'SOME CHECKS FAILED')+' (%.0f s)'%(time.time()-t0)); raise SystemExit(not all(al))
