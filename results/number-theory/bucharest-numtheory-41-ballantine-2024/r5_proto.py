# r5_proto.py -- NOT a proof. Float64 exploration of the continuous marked-mixture identity
#   (log E~)''(x) = E_pi[l''(x-M)] + Var_pi(l'(x-M)),  pi(m) ~ c_j(m) M(x-m),
# with (a) exact conditional moments of M | J=j at tilt s (Newton recursion), (b) the cycle bound
#   Var_s(M) <= sum_k [ v_k z_k/(1-z_k) + (w_k-mu1)^2 z_k/(1-z_k)^2 ],  z_k = rho_up x_k,
# (c) mean bounds.  Prints ratios and the would-be margin n^2*G/j.
import numpy as np, math, sys
from scipy.optimize import brentq
C=math.pi*math.sqrt(2/3); c=C/2
def lam(x): return math.sqrt(x-1/24)
def Lder(l):
    y=C*l
    g1=C+C/(y-1)-3/l
    g2=-C*C/(y-1)**2+3/l**2
    g3=2*C**3/(y-1)**3-6/l**3
    return g1,g2,g3
def l1(x):
    l=lam(x); g1,g2,g3=Lder(l); return g1/(2*l)
def l2(x):
    l=lam(x); g1,g2,g3=Lder(l); return (l*g2-g1)/(4*l**3)
def l3(x):
    l=lam(x); g1,g2,g3=Lder(l); return (l*l*g3-3*l*g2+3*g1)/(8*l**5)
def ks(t,K):
    k=np.arange(1,K+1,dtype=float); q=np.exp(-t*k)
    return k*q/(1-q), k/(1-q), k*k*q/(1-q)**2
def exact(t,j):
    K=int(80/t)+5
    x,w,v=ks(t,K)
    rho=j/x.sum()*0.5; xs=rho*x
    p=np.zeros(j+1); dp=np.zeros(j+1); d2p=np.zeros(j+1); pw=xs.copy()
    for r in range(1,j+1):
        p[r]=pw.sum(); dp[r]=-r*(pw*w).sum(); d2p[r]=(r*r*pw*w*w+r*pw*v).sum(); pw=pw*xs
    h=np.zeros(j+1); dh=np.zeros(j+1); d2h=np.zeros(j+1); h[0]=1
    for m in range(1,j+1):
        rr=np.arange(1,m+1)
        h[m]=np.sum(p[rr]*h[m-rr])/m
        dh[m]=np.sum(dp[rr]*h[m-rr]+p[rr]*dh[m-rr])/m
        d2h[m]=np.sum(d2p[rr]*h[m-rr]+2*dp[rr]*dh[m-rr]+p[rr]*d2h[m-rr])/m
    mu=-dh[j]/h[j]; var=d2h[j]/h[j]-mu*mu
    return mu,var, rho*h[j-1]/h[j]
def bounds(t,j):
    K=int(80/t)+5
    x,w,v=ks(t,K)
    p1=x.sum(); mu1=(x*w).sum()/p1
    Phi=lambda r: np.sum(x*r/(1-x*r))
    rlo=brentq(lambda r:Phi(r)-j,0,min(j/p1,0.999999/x[0]))
    # improved upper bound: j >= rho_j [p1 + sum_{r>=2} p_r prod_{i=1}^{r-1} rlo (1-i/j)]
    acc=p1; pr=x.copy(); prod=1.0
    for r in range(2,j+1):
        prod*=rlo*(1-(r-1)/j); pr=pr*x
        term=pr.sum()*prod; acc+=term
        if term<1e-18*acc: break
    rup=j/acc
    z=x*rup
    if z[0]>=1: return None
    V=np.sum(v*z/(1-z))+np.sum((w-mu1)**2*z/(1-z)**2)
    mulo=j*mu1+np.sum((w-mu1)*z/(1-z))      # a_r<=0 terms with rho_up
    muhi=j*mu1
    return dict(rlo=rlo,rup=rup,V=V,mulo=mulo,muhi=muhi,x1z=z[0],p1=p1)
def run(n,j):
    m0=2*j*math.sqrt(n)/c
    for it in range(100):
        t=l1(n-m0); mu,var,rho=exact(t,j)
        if abs(mu-m0)<1e-9*m0: break
        m0=0.5*(m0+mu)
    B=bounds(t,j)
    kap=lambda m:-l2(n-m)
    gain=kap(mu)-kap(0); loss=kap(mu)**2*var
    out="n=%.0e j=%5d al=%.3f beta=%.3f m0/n=%.3f | V/(2j/t^2)=%.4f" % (n,j,j/math.sqrt(n),j*t,mu/n,var*t*t/(2*j))
    if B:
        out+=" Vcyc/V=%.4f rho:[%.4f,%.4f] mu:[%.4f,%.4f] x1z=%.3f" % (B['V']/var,B['rlo']/rho,B['rup']/rho,B['mulo']/mu,B['muhi']/mu,B['x1z'])
    else: out+=" (rho_up condensed)"
    out+=" | gauss n^2(gain-loss)/j=%.3f gain/loss=%.2f" % (n*n*(gain-loss)/j, gain/loss)
    print(out); sys.stdout.flush()
if __name__=="__main__":
    for n in [1e5,1e6,1e7]:
        for al in [0.05,0.1,0.2,0.4,0.7,1.0,1.5,2.0]:
            j=int(round(al*math.sqrt(n)))
            if j<21 or j>2500: continue
            run(n,j)
