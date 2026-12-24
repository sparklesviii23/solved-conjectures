# r5_proto2.py -- NOT a proof. Float64 prototype of the chain of proof_r5.md (marked mixture, tilt + cycle bounds)
# at single points (s, j).  Prints n^2 * (gain_lo - loss_hi) and the pieces.
import numpy as np, math, sys
from scipy.optimize import brentq
sys.path.insert(0,'.')
from r5_proto import l1,l2,l3,exact,C,c
def ks(t,K):
    k=np.arange(1,K+1,dtype=float); q=np.exp(-t*k)
    return k*q/(1-q), k/(1-q), k*k*q/(1-q)**2
class Pt:
    def __init__(s_,t,j):
        K=int(90/t)+5; x,w,v=ks(t,K); s_.x,s_.w,s_.v=x,w,v
        p1=x.sum(); mu1=(x*w).sum()/p1
        rlo=brentq(lambda r: np.sum(x*r/(1-x*r))-j,0,min(j/p1,0.999999/x[0]))
        # eta: rho_up/rho_lo-1 <= sum_r p_r rlo^{r-1} r(r-1)/(2j) / p1
        R=[];pr=x.copy();eta=0.0;r=1
        abar=[0.0]; prs=[p1]
        while True:
            r+=1; pr=pr*x; P=pr.sum(); A=(pr*(w-mu1)).sum()
            prs.append(P); abar.append(A)
            term=P*rlo**(r-1)*r*(r-1)/(2*j)/p1; eta+=term
            if P*rlo**r < 1e-20*j or r>=j: break
        rup=rlo*(1+eta)
        Hhi=np.array([rup**rr for rr in range(1,r+1)])
        Hlo=np.array([rlo**rr*np.prod([max(0,1-i/j) for i in range(rr)]) for rr in range(1,r+1)])
        ab=np.array(abar)
        muhi=j*mu1+np.sum(Hlo[1:]*ab[1:]); mulo=j*mu1+np.sum(Hhi[1:]*ab[1:])
        s_.a=0.5*(muhi+mulo); s_.delta=0.5*(muhi-mulo)
        z=x*rup; s_.z1=z[0]
        s_.V=np.sum(v*z/(1-z))+np.sum((w-mu1)**2*z/(1-z)**2) if z[0]<1 else float('inf')
        s_.j=j; s_.t=t; s_.mu1=mu1
def Ninv(s):   # l'(N)=s
    return brentq(lambda N: l1(N)-s, 300, 1e18)
def chain(s,j,verbose=False,frac=0.25):
    P=Pt(s,j); a,delta=P.a,P.delta; Np=Ninv(s); xx=Np+a; n=xx
    K0=frac*Np
    kap=lambda y:-l2(y)            # kappa as function of the argument y = x-m
    ka=kap(Np)
    # gamma: sup_{0<u<=Np-K0} log(kap(Np-u)/ka)/u
    us=np.linspace(1,Np-K0,400); gam=max(math.log(kap(Np-u)/ka)/u for u in us)*1.0001
    # V over tilt range: crude, use V at s-3*gam-zeta .. s+zeta  (prototype: evaluate at ends)
    sig=math.sqrt(P.V); zeta=1/sig
    Vs=[Pt(ss,j).V for ss in (s-2*gam-zeta, s+zeta)]+[P.V]
    Vm=max(Vs)
    def mgf(th):   # upper bound E_s e^{th u}, th>0 or <0
        return math.exp(abs(th)*delta+th*th*Vm/2)
    def m2(th):    # upper bound E_{s-th}[u^2]
        return Vm+(delta+abs(th)*Vm)**2
    Eu2e2g=mgf(2*gam)*m2(2*gam)
    Eu3neg=mgf(-zeta)*m2(zeta)/(math.e*zeta)
    Eu2eg=mgf(gam)*m2(gam)
    ED=ka/2*(Eu2eg+gam*Eu3neg)
    Z=1-ED
    loss=ka**2*(Eu2e2g+2*gam*Eu3neg)/Z
    Eu3pos=mgf(gam+zeta)*m2(gam+zeta)/(math.e*zeta)
    dpi=(delta+ka/2*Eu3pos)/Z        # a - E_pi M <= dpi
    gain=kap(Np+dpi)-kap(Np+a)
    G=gain-loss
    # exact comparison
    mu,var,rho=exact(s,j)
    al=j/math.sqrt(n)
    print("n=%.3e j=%6d al=%.3f beta=%.3f a/n=%.3f | V/Vex=%.4f d/sig=%.4f ED=%.3f g*sig=%.3f | n2gain/j=%.3f n2loss/j=%.3f n2G=%.2f  ideal(gain/(ka^2 Vex))=%.2f"
          %(n,j,al,j*s,a/n,P.V/var,delta/sig,ED,gam*sig,n*n*gain/j,n*n*loss/j,n*n*G,gain/(ka**2*var)))
    return n*n*G
if __name__=="__main__":
    for n in [3e4,1e5,1e6,1e8]:
        for al in [0.02,0.05,0.1,0.15,0.2,0.25,0.3,0.4]:
            j=int(round(al*math.sqrt(n)))
            if j<21 or j>3000: continue
            s=l1(n*(1-1.56*al))   # rough start; adjust so that N'+a ~ n
            for it in range(30):
                P=Pt(s,j); Np=Ninv(s); s=s*math.sqrt((Np+P.a)/n)
            chain(s,j)
