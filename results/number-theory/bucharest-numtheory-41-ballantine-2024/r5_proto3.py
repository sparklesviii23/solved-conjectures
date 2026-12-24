# r5_proto3.py -- NOT a proof. Float prototype of the exact chain of proof_r5.md Section 3 at points (s, j).
import numpy as np, math, sys
from scipy.optimize import brentq
sys.path.insert(0,'.')
from r5_proto import l1,l2,C,c
from r5_proto2 import Pt, Ninv
def G0(v): return ((2/v)*((1-v)**-0.5-1))**2 if v!=0 else 1.0
def GD(v): return (2/v**2)*(4-2*v-4*math.sqrt(1-v)) if v!=0 else 1.0
def bconst(Gf,lin,vmin,vmax):
    vs=np.concatenate([np.linspace(vmin,-1e-4,2000),np.linspace(1e-4,vmax,2000)])
    return max((Gf(v)-math.exp(lin*v))/v**2 for v in vs)
class _S: pass
s_=_S()
def chain(s,j,pr=False):
    P=Pt(s,j); a,dl=P.a,P.delta; Np=Ninv(s); x=Np+a; n=x
    K0=n/40+2; u1=Np/4
    kap=lambda y:-l2(y); ka=kap(Np)
    Y=C*math.sqrt(Np); kY=1-6/Y+(2*Y-1)/(Y-1)**2; epsL=(1/kY)**2-1
    vmin=-a/Np
    bL=bconst(G0,1.5,vmin,0.25); bD=bconst(GD,0.5,vmin,0.25)
    gL=0.75/Np; BL=bL/Np**2; gD=0.25/Np; BD=bD/Np**2
    g2=max(math.log(GD(v))/(v*Np) for v in np.linspace(1e-4,0.25,500))
    Vcache={}
    def Vup(ss):
        if ss not in Vcache: Vcache[ss]=Pt(ss,j).V
        return Vcache[ss]
    V0=P.V; sig=math.sqrt(V0); zeta=1/sig
    def Vbar(lo,hi): return max(Vup(lo),Vup(hi))
    NG=16
    def logmgf_and_shift(th):
        # returns upper bounds for log E_s e^{th u} and for |E_{s-th}M - a|
        if th==0: return 0.0, dl
        sg=1 if th>0 else -1; T=abs(th)
        hs=[T*i/NG for i in range(NG+1)]
        Vb=[Vbar(s-sg*hs[i],s-sg*hs[i+1]) if sg>0 else Vbar(s+hs[i],s+hs[i+1]) for i in range(NG)]
        lm=T*dl; sh=dl
        for i in range(NG):
            h0,h1=hs[i],hs[i+1]
            lm+=Vb[i]*((T-h0)**2-(T-h1)**2)/2
            sh+=Vb[i]*(h1-h0)
        return lm, sh
    def mgf(th): return math.exp(logmgf_and_shift(th)[0])
    def m2(th):
        lm,sh=logmgf_and_shift(th); return Vup(s-th)+sh*sh
    def Eu2e(th): return mgf(th)*m2(th)
    Eu2=V0+dl*dl
    # 4th moment
    Eu4=min(12*(mgf(z)+mgf(-z))/z**4 for z in [zeta*f for f in (0.6,0.8,1.0,1.3)])
    # tails: theta<=s/2
    best=(1e300,None)
    for f in (0.3,0.5,0.7,0.8,0.9,0.95):
        tt=f*s; val=-tt*u1+logmgf_and_shift(tt)[0]
        if val<best[0]: best=(val,tt)
    th=best[1]; Ptail=math.exp(best[0])
    zt=min(zeta,0.5*(s-th)); Eutail=math.exp(-th*u1)*mgf(th+zt)/(math.e*zt)
    ED=ka/2*(Eu2e(gD)+BD*Eu4+epsL*Eu2)
    Z=1-Ptail-ED
    lpK=l1(K0)
    def tailbest(u0,p2):
        best=1e300
        for f in (0.3,0.5,0.7,0.8,0.9,0.95,0.98):
            tt=f*s; lm,sh=logmgf_and_shift(tt)
            val=math.exp(min(600,-tt*u0+lm))*((Vup(s-tt)+sh*sh) if p2 else 1.0)
            best=min(best,val)
        return best
    levels=[0.25,0.4,0.55,0.7,0.85]
    tl=0.0
    for i in range(len(levels)-1):
        v1=levels[i+1]*Np/(Np-1/24); rho2=(1-v1)**-3
        tl+=ka**2*rho2*tailbest(levels[i]*Np,True)
    tl+=lpK**2*tailbest(levels[-1]*Np,False)
    loss=ka**2*(Eu2e(2*gL)+BL*Eu4+epsL*Eu2)/Z+tl/Z
    dnum=dl+2*Eutail+ka/2*Eu2e(g2+zeta)/(math.e*zeta)
    gain=kap(Np+dnum/Z)-kap(x)
    G=gain-loss; s_.dbg=(Ptail,Eu2e(2*gL)/V0,BL*Eu4/V0,epsL,Z,th*u1,lpK**2*Ptail*n*n/j)
    if pr:
        print("n=%.3e j=%5d al=%.3f be=%.3f a/n=%.3f| ED=%.3f Eu4/3V2=%.1f gLsig=%.3f| gain=%.3f loss=%.3f n2G=%.1f"
          %(n,j,j/math.sqrt(n),j*s,a/n,ED,Eu4/(3*V0*V0),gL*sig,n*n*gain/j,n*n*loss/j,n*n*G))
    return n*n*G
def at(n,j,pr=True):
    s=l1(n*0.7)
    for it in range(40):
        P=Pt(s,j); Np=Ninv(s); s=s*math.sqrt((Np+P.a)/n)
    return chain(s,j,pr)
if __name__=="__main__":
    for n in [1e4,3e4,1e5,1e6,1e8]:
        for al in [0.05,0.1,0.15,0.2,0.25,0.3,0.35]:
            j=int(round(al*math.sqrt(n)))
            if j<21 or j>3500: continue
            at(n,j)
