"""Checks for PROOF-THIRD.md.  usage: python check_third.py   (numpy, scipy; about one minute)
Part 1: Lemmas 10, 11 (depths, wavenumbers).  Part 2: Theorem 11 (steep seabeds).  Part 3: Theorem 12 (condition E).  Tests, not proofs."""
import numpy as np
from scipy.integrate import cumulative_simpson as cs
A=np.array([0,1,1,1.]);C=np.array([1,1,-1,2.]);B=np.array([1,1,1,0.]);V=np.array([-1,-2,-1,-2.])
Lam=lambda a,b: sum(a[...,j]*b[...,j+1]-a[...,j+1]*b[...,j] for j in range(3))
ok=True
def say(c,t):
    global ok; ok&=bool(c); print('PASS' if c else 'FAIL',t)
say(max(abs(Lam(A,C)),abs(Lam(C,B)),abs(Lam(C,V)))==0,'Lam(A,C)=Lam(C,B)=Lam(C,v)=0 exactly')
bump=lambda x:np.where(abs(x)<1,np.exp(1-1/np.maximum(1-np.minimum(x*x,1),1e-300)),0.)
def step(x):
    x=np.clip(x,0,1);a=np.where(x>0,np.exp(-1/np.maximum(x,1e-9)),0);b=np.where(x<1,np.exp(-1/np.maximum(1-x,1e-9)),0);return a/(a+b)
def profile(S,eta=.04,w=.02,n=6400,mode='good'):
    u=np.linspace(0,1,n+1); du=u[1]                           # du: parameter step; cell length U chosen so that theta(U)=theta(0)+2
    U=2+0.; 
    psi=lambda y:bump((y-1.)/w)
    # fold near u=1: theta'=1-2psi, s'=(1+1/S)psi, then slow return
    I=w*np.trapezoid(bump(np.linspace(-1,1,20001)),np.linspace(-1,1,20001)); U=2+2*I
    y=u*U; th1=1-2*psi(y); th=np.r_[0,cs(th1,x=y)]; s1=(1+1/S)*psi(y); a=1+w+.02; L=.5
    tot=(1+1/S)*I; s=np.r_[0,cs(s1,x=y)]-tot*step((y-a)/L)
    r=np.zeros((n+1,4)); p=step((y-.1)/.7); q=step((y-a-L-.03)/.35)
    r=eta*(A+(C-A)*p[:,None]+(B-C)*q[:,None])+s[:,None]*V
    if mode=='bad': r=eta*(A+(B-A)*step((y-.1)/.7)[:,None])+s[:,None]*V    # straight way A -> B: Lam not 0
    return y,U,th,r
def field(S,eps,F,mode='good',ret=False,**k):
    y,U,th,r=profile(S,mode=mode,**k); n=len(y)-1; M=11; g=y[1]          # cells -1..9
    Th=np.concatenate([th[:-1]+2*j for j in range(-1,M-1)]); R=np.zeros(len(Th))
    for j in range(4): R[(j+1)*n:(j+2)*n]=r[:-1,j]
    sh=lambda f,k: np.r_[np.zeros(k*n),f[:len(f)-k*n]]
    d=lambda f:np.gradient(f,g,edge_order=2); ci=lambda f:np.r_[0,np.cumsum((f[1:]+f[:-1])/2)*g]
    N=len(Th)-n
    def terms(rho,sig,sF,lin=False):
        p,q=sig[:N],sig[n:]; x=(p+q)/2; t=(p-q)/2; a,b=rho[:N],rho[n:]; Q=ci(rho*d(sig)); J=Q[n:]-Q[:N]
        v=a+b+eps**2*.375*t*J; tu,xu=d(t),d(x); w2=1/(1+eps*x)
        Kt=.375*(J-t*(a+b)); Kx=.375*t*(b-a)
        return v,tu,w2,x,eps*(xu*Kt+tu*Kx)
    def Ssum(b): 
        b=np.r_[b,np.zeros(n)]; o=np.zeros_like(b)
        for i in range(1,M): o+=sh(b,i)
        return o
    sig=Th-2*R
    for _ in range(40):
        v,tu,w2,x,k_=terms(R,sig,F); b=(-(np.sqrt(1+eps*x)-1)/eps+(.5+F)*w2*v)*tu-k_
        new=Th-2*R-2*eps*ci(Ssum(b)); new=np.where(True,new,0); err=abs(new-sig).max(); sig=new
        if err<1e-13: break
    e=np.zeros_like(R)
    for _ in range(40):
        vp,tu,w2,x,_k=terms(R,sig,F); ve,_,_,_,ke=terms(e,sig,F)
        bd=(2*F*vp-eps*(.5-F)*ve)*w2*tu+eps*ke
        new=ci(Ssum(bd)); err=abs(new-e).max(); e=new
        if err<1e-14: break
    p,q=sig[:N],sig[n:]; x=(p+q)/2; t=(p-q)/2; xu,tu=d(x),d(t); i=slice(0,5*n)      # rings
    # static part: fit c1+c2*sigma in cell 6..7, rest is the wave
    c=slice(6*n,8*n); X=np.vstack([np.ones(2*n),sig[c],eps*sig[c]**2]).T; res=e[c]-X@np.linalg.lstsq(X,e[c],rcond=None)[0]
    inn=slice(n,5*n)
    return dict(wave=eps*abs(res).max(),slope=(-tu[i]/xu[i]).max(),slmin=(-tu[i]/xu[i]).min(),xu=xu[i].min(),dsig=d(sig)[inn].min(),amp=abs(t[i]+1).max(),depth=t[6*n]+1)
def depths():
    f=5e-5; om=np.array([7.2921e-5,1.37880e-4,1.40519e-4,1.45444e-4]); N=lambda z:3e-3*np.exp(z/2.); z=np.linspace(0,-4.5,20001)
    c=np.sqrt((N(z)[:,None]**2-om**2)/(om**2-f**2)); h=z[0]-z[1]; H=np.vstack([np.zeros(4),np.cumsum((c[1:]+c[:-1])/2*h,0)]); L=np.log(H[1:]); d=-z[1:]
    say(all((np.diff(L[:,j]-L[:,k])>0).all() for j in range(4) for k in range(j+1,4)),'Lemma 10: H_j/H_k increases with depth, K1 N2 M2 S2')
    at=lambda x:min(np.searchsorted(d,x),len(d)-1); e=[3.8,3.0,2.2]; dj=[4.4,3.4,2.6,1.6]; b=[0.]
    for j in range(3): b.append(b[-1]+L[at(e[j]),j]-L[at(e[j]),j+1])
    G=L+np.array(b); q=max(np.exp(np.delete(G[at(x)],j).max()-G[at(x),j]) for j,x in enumerate(dj))
    say(q<1 and all(G[at(x)].argmax()==j for j,x in enumerate(dj)),'Lemma 10: (38) with four tides, 1-q = %.1e'%(1-q))
    # Lemma 11: first order of kappa^2 d^2 for small d
    from scipy.linalg import eigh
    def kap(N2,w,d,n=1500):          # linear elements, Neumann
        zz=np.linspace(0,-d,n+1); m=(zz[1:]+zz[:-1])/2; g=(w*w-f*f)/(N2(m)-w*w); h=d/n
        K=np.diag(np.r_[g,0]+np.r_[0,g])-np.diag(g,1)-np.diag(g,-1); M=(np.diag(np.r_[1,np.full(n-1,2),1.])*2+np.diag(np.ones(n),1)+np.diag(np.ones(n),-1))/6
        return eigh(K/h,M*h,eigvals_only=True,subset_by_index=[1,3])
    N0=3e-3; a=.5*N0**2; N2=lambda z:N0**2+a*z; w=om[2]; d=.02; k1,k0=kap(N2,w,d),kap(lambda z:N0**2+0*z,w,d); r=(k1/k0-1)/d; ex=a/(2*(N0**2-w*w))
    say(abs(r/ex-1).max()<.02,'Lemma 11: first-order change of the wavenumbers, modes 1-3, relative error %.1e'%abs(r/ex-1).max())
def steep():
    for S in (3,8):
        o=field(S,1e-4,.5); say(o['xu']>0 and o['dsig']>0 and o['slope']>S,'Lemma 13, S=%g: graph (min x_u %.3f), surface points in order (min %.3f), slope %.2f to %.2f, height %.3f H'%(S,o['xu'],o['dsig'],o['slmin'],o['slope'],o['amp']))
        g=[field(S,e,.5)['wave'] for e in (.02,.01,.005)]; b=[field(S,e,.5,mode='bad')['wave'] for e in (.02,.01,.005)]
        say(3<g[0]/g[1]<5 and 3<g[1]/g[2]<5,'profile with W=0: wave of the other circular tide is O(R^-2): '+' '.join('%.1e'%x for x in g))
        say(1.7<b[1]/b[2]<2.3,'control, W not 0: only O(R^-1): '+' '.join('%.1e'%x for x in b))
def condE():
    from scipy.integrate import solve_ivp
    rng=np.random.default_rng(1); lo,hi=9,-9
    for _ in range(200):
        F2=rng.uniform(-1,1); m=rng.choice([-2,2]); a=rng.uniform(.1,8,3); x0=rng.uniform(0,3,3); de=lambda x:sum(a*np.exp(-((x-x0)/.2)**2))
        s=solve_ivp(lambda x,w:4-w*w-de(x)*(w-m*F2),(-1,5),[2.],rtol=1e-9,atol=1e-11,max_step=.05); lo=min(lo,s.y[0].min()); hi=max(hi,s.y[0].max())
    say(lo>-2 and hi<2+1e-6,'Theorem 12: -2 < g <= 2 in 200 random profiles, smallest g+2 = %.2f'%(lo+2))
depths(); steep(); condE(); print('ALL PASS' if ok else 'FAILED')
