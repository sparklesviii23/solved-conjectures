# r4_smallalpha_proto.py -- NOT a proof: float64 prototype of the marked-mass mixture bound of proof_r4.md,
# Section 4.2 (a failed attempt).  For (n, j) it evaluates, with exact k-sums but without rigorous error control,
# the chain  gain = L3 * (lower bound of E_pi[m])  versus  loss = c'^2 * (upper bound of Var_pi psi(m)),
# where pi(m) ~ c_j(m) p(n-m), using: rho_j bounds from Newton's identity and log-concavity, the conditional
# variance bound via negative association (factor 3/2 too large), tangent tilting of p(n-m) at m0, Chernoff tails.
# Printed S/j = n^2 (gain - loss)/j; the method would prove (ii) at (j, n) only if S >= 1 (with rigorous errors).
import numpy as np, math
from scipy.optimize import brentq, minimize_scalar
C=np.pi*np.sqrt(2/3); c=C/2
def lam(x): return np.sqrt(x-1/24)
def ellp(x):
    l=lam(x); y=C*l; h1=1+1/(y-1)-3/y
    return c/l*h1
def ksums(t,K):
    k=np.arange(1,K+1,dtype=float); q=np.exp(-t*k)
    return k, k*q/(1-q), k/(1-q), k*k*q/(1-q)**2
def nu_bounds(t,j,n):
    K=int(min(n+1, 80/t))+5
    k,x,w,v=ksums(t,K)
    p1=x.sum(); rhi=j/p1
    assert rhi*x[0]<1
    Phi=lambda r: np.sum(x*r/(1-x*r))-j
    rlo=brentq(Phi,0,rhi)
    z=x*rhi
    mulo=rlo*np.sum(w*x); muhi=np.sum(w*z/(1-z))
    V=np.sum(v*z/(1-z))+np.sum((w-w[0])**2*z*(1+z)/(1-z)**2)
    return dict(p1=p1,rlo=rlo,rhi=rhi,mulo=mulo,muhi=muhi,V=V)
def logmgf(t,j,s,n,p1t):
    """upper bound for log E_nu e^{s m}, s < t (s may be negative)."""
    tt=t-s
    K=int(min(n+1,80/tt))+5
    k,x,_,_=ksums(tt,K)
    def f(ly):
        y=math.exp(ly)
        if y*x[0]>=1: return 1e300
        return np.sum(-np.log1p(-y*x))-j*ly-j*math.log(p1t)+math.lgamma(j+1)
    r=minimize_scalar(f,bounds=(math.log(1e-12/x[0]),math.log(0.999/x[0])),method='bounded')
    return r.fun
def crit(n,j,kw=6.0,k1=2.0,verbose=False):
    m0=2*j*np.sqrt(n)/c
    for it in range(60):
        t=ellp(n-m0); B=nu_bounds(t,j,n)
        new=0.5*(B['mulo']+B['muhi'])
        if abs(new-m0)<1e-10*m0: break
        m0=new
    V=B['V']; sd=math.sqrt(V); p1=B['p1']
    Ex2=V+(0.5*(B['muhi']-B['mulo']))**2        # E_nu (m-m0)^2
    w=kw*sd; w1=k1*sd
    if m0+w>n-400: return None
    # Chernoff tails
    SG=[0.02,0.05,0.1,0.2,0.4,0.8,1.5,3,6]
    def lmg(sv):
        if sv>=0.95*t: return 1e300
        return logmgf(t,j,sv,n,p1)
    def tailR(a):   # nu(m >= m0+a)
        best=min(lmg(f/sd)-(f/sd)*(m0+a) for f in SG)
        return math.exp(min(best,50))
    def Etail_m(a):  # E[m; m>=m0+a] <= e^{-sA} E e^{(s+e)m}/(e*E), e = 1/m0
        A=m0+a; ee=1.0/m0
        best=min(lmg(f/sd+ee)-(f/sd)*A-math.log(ee*math.e) for f in SG)
        return math.exp(min(best,50))
    def Ex2tail(a):  # E[x^2; x>a] <= e^{L(s)-s a}(a^2 + 2a/s + 2/s^2), L(s) = log E e^{s x}
        best=1e300
        for f in SG:
            sv=f/sd
            L=lmg(sv)-sv*m0
            best=min(best, L-sv*a+math.log(a*a+2*a/sv+2/sv**2))
        return min(math.exp(min(best,50)), Ex2)
    pR=tailR(w)
    EmR=Etail_m(w)
    X2R=Ex2tail(w1)
    eps=1e-30
    b1=C/8*(1+eps)*lam(n-m0-w1)**-3; bw=C/8*(1+eps)*lam(n-m0-w)**-3
    ED=b1*Ex2+(bw-b1)*X2R
    nuW=1-pR
    Den=nuW*math.exp(-ED/nuW)
    gnum=B['mulo']-EmR-(m0+w1)*b1*Ex2-(m0+w)*(bw-b1)*X2R
    mean_pi=gnum                                  # e^{-2eta} ~ 1
    psip1=0.5*(n-m0-w1-1/24)**-1.5; psipw=0.5*(n-m0-w-1/24)**-1.5
    Ex2pi=Ex2/Den
    m1=m0+w
    piB2=(2/(n-m1)*pR+tailR((n+m1)/2-m0)/301)/Den
    L3=C/8*lam(n+1)**-5*(3-24/(C*lam(n+1)))
    cp=C/2
    Vphi=cp**2*((psip1**2*Ex2+(psipw**2-psip1**2)*X2R)/Den+piB2)
    a=0.08
    gain=L3*mean_pi; loss=math.exp(a)*Vphi
    S=(gain-loss)*n*n
    if verbose=='dbg':
        print('mulo',B['mulo'],'m0',m0,'sd',sd,'EmR',EmR,'ED',ED,'X2R',X2R,'b1Ex2',b1*Ex2,'Den',Den,'pR',pR,'mean_pi',mean_pi,'gain n2',gain*n*n,'loss main',math.exp(a)*cp**2*psip1**2*Ex2pi*n*n,'loss B2',math.exp(a)*cp**2*piB2*n*n, 'L3*n^2.5',L3*n**2.5)
    if verbose:
        print("n=%.0e j=%d al=%.3f mlo/mhi=%.4f Vt2/2j=%.3f ED=%.3f pR=%.1e Den=%.3f gain=%.2f loss=%.2f S=%.2f S/j=%.3f"%(
            n,j,j/math.sqrt(n),B['mulo']/B['muhi'],V*t*t/(2*j),ED,pR,Den,gain*n*n,loss*n*n,S,S/j))
    return S

if __name__ == "__main__":
    print("columns: n, j, alpha, mulo/muhi, V t^2/(2j), E[D], pR, Den, gain n^2, loss n^2, S, S/j")
    for n in [1e5, 1e6, 1e8]:
        for al in [0.02, 0.05, 0.1, 0.2]:
            j = int(round(al*math.sqrt(n)))
            if j < 14: continue
            crit(n, j, kw=10.0, verbose=True)
