"""Theorem 3: the outer side with the neck, shells and the light ray N, by numerical integration."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def run(m,Lam,eps,rho_c=.5,verbose=True):
    H=1.; q0=(H*H-Lam/3)/2; c=rho_c*q0                                    # flat model: H^2 = 2 q0 + Lambda/3
    F=lambda f:1-2*m/f-2*c*f*f-Lam*f*f/3; f0=brentq(F,2*m*.5,2*m*1.5); fs=(m/(q0-c))**(1/3)
    S=lambda z:np.where(z<=0,0,np.where(z>=1,1,3*np.clip(z,0,1)**2-2*np.clip(z,0,1)**3)); w=.02*q0
    def q(f): a=m/f**3+c; return q0+w*np.logaddexp(0,np.clip((a-q0)/w,-60,1e9))  # smooth maximum
    ww=lambda f:H*S((f-3*f0)/(eps-3*f0))
    dq=lambda f:(q(f*(1+1e-6))-q(f*(1-1e-6)))/(2e-6*f); dw=lambda f:(ww(f*(1+1e-6))-ww(f*(1-1e-6)))/(2e-6*f)
    # shells: f = f0 (1+x^2), x>=0
    x=np.concatenate([np.linspace(0,1.2,500),np.geomspace(1.2,np.sqrt(3*eps/f0),700)[1:]]); f=f0*(1+x*x); Q,W=q(f),ww(f); Q[0]=m/f0**3+c
    cond=(np.diff(Q)<=1e-12*Q[1:]).all() and (np.diff(Q*f**3)>0).all() and (np.diff(W)>=0).all() and (1+f[1:]**2*(W[1:]**2-2*Q[1:]-Lam/3)>0).all()
    qp,wp=dq(f),dw(f); n=len(f)
    def rhs(t,Y):
        a,ad,y,yd,z,zd=Y.reshape(6,-1); a=np.maximum(a,2e-2); k=2*Q/a**3+Lam/3; live=(Y[:n]>2.1e-2)
        return np.concatenate([ad*live,(-Q/a**2+Lam*a/3)*live,yd*live,(k*y-1/a**2)*live,zd*live,k*z*live])
    Y0=np.concatenate([np.ones(n),W,np.zeros(n),np.zeros(n),np.zeros(n),np.ones(n)])
    T=1.0; tc=np.pi*m*2; tt=np.unique(np.concatenate([np.linspace(0,1.5*tc,900),np.geomspace(1.5*tc,T,300)]))
    s=solve_ivp(rhs,(0,T),Y0,method='DOP853',t_eval=tt,rtol=1e-9,atol=1e-11); a,ad,y,yd,z,zd=s.y.reshape(6,n,-1)
    alive=a>.03; Rf=a+f[:,None]*(y*qp[:,None]+z*wp[:,None]); R=f[:,None]*a; Rt=f[:,None]*ad
    nocross=(Rf-a)[alive].min()>-1e-7 and (np.diff(R,axis=0)[alive[1:]&alive[:-1]]>0).all()
    aF=(1.5*0+a[-1]); flat=f>=eps*1.0; # exact model for f>=eps
    ex=solve_ivp(lambda t,v:[v[1],-q0/v[0]**2+Lam*v[0]/3],(0,T),[1,H],t_eval=tt,rtol=1e-11,atol=1e-13).y[0]
    same=abs(a[flat]/ex-1).max()
    # ray N in x on the double cover (x<0 is the room side); dr/dt=1/Rf, dr=df/sqrt(F_t), near the neck f=f0(1+x^2)
    e=np.sqrt(np.maximum(1+f**2*(W**2-2*Q-Lam/3),0)); drdx=np.empty(n); drdx[1:]=2*f0*x[1:]/e[1:]; drdx[0]=drdx[1]
    from scipy.interpolate import RectBivariateSpline as RB
    iR,iRt,iRf=[RB(x,tt,u,kx=1,ky=1) for u in (R,Rt,Rf)]; res=[]
    for x0 in (-.02,-.1,-.3,-.6,-1.,-2.):
        X,t=x0,0.; crossed=False; mx=0.; thmax=-9; end='time'
        while t<T:
            A=abs(X); al=iR(A,t)[0,0]/(f0*(1+A*A))
            if al<.05: end='singularity'; break
            v=1/(iRf(A,t)[0,0]*np.interp(A,x,drdx)); dt=min(2e-3*m,2e-3*m+.002*t); X+=v*dt; t+=dt
            if X>0:
                crossed=True; mx=max(mx,iR(abs(X),t)[0,0]); thmax=max(thmax,iRt(abs(X),t)[0,0]+np.interp(X,x,e))
        res.append((x0,crossed,mx/f0,thmax,end,t/m))
    good=cond and nocross and same<1e-7 and all((not cr) or (b<1 and th<1e-3) for _,cr,b,th,_,_ in res) and all(z[4]=='singularity' for z in res)
    print('PASS' if good else 'FAIL','m=%g Lambda=%g eps=%g: conditions (8) %s, no crossing %s, outer shells equal to the flat model to %.0e'%(m,Lam,eps,cond,nocross,same))
    for z in res: print('     ray from x=%5.2f: %s; ends at %s, t=%.2f m'%(z[0],('passes the neck, then largest R/f0 = %.4f, largest theta = %.4f'%z[2:4]) if z[1] else 'does not pass the neck',z[4],z[5]))
for p in ((1e-3,0.,.3),(1e-3,2.,.3),(3e-3,1.,.4)): run(*p)
