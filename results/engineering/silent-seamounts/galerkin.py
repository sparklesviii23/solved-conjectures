"""Second solver for the full radiation problem, written separately from march.py and radiate.py.
Weak (energy) form, Galerkin method in the vertical with Legendre polynomials or B-splines in t/h(r), first-order system in r
(DOP853), matching to Bessel functions over the flat top and to outgoing Hankel functions outside."""
import numpy as np
from numpy.polynomial import legendre as L
from scipy.integrate import solve_ivp
from scipy.interpolate import make_interp_spline, BSpline
from scipy.linalg import eigh
from scipy.special import jv, jvp, hankel1, h1vp

import os
BASE=os.path.dirname(os.path.abspath(__file__))+'/'
def load(i):
    fn=BASE+f'seabed_{i}.csv'; head=open(fn).readline()
    F=float(head.split('F=')[1].split(';')[0]); d=np.loadtxt(fn,delimiter=',',skiprows=1)
    rout=float(head.split('r>=')[1].split(';')[0])
    return F,d[:,0],d[:,1],d[:,2],d[:,3],rout

class Bed:
    """depth h(r) with quintic spline of the depth column (slope column not used)"""
    def __init__(s,r,h,k=5):
        s.r0=r[0]; s.r1=r[-1]; s.h0=h[0]; s.h1=h[-1]
        s.S=make_interp_spline(r,h,k=k); s.D=s.S.derivative(1); s.D2=s.S.derivative(2)
    def __call__(s,r): return float(s.S(r)),float(s.D(r))

class FunBed:
    def __init__(s,r0,r1,f,df): s.r0,s.r1,s.f,s.df=r0,r1,f,df; s.h0=f(r0); s.h1=f(r1)
    def __call__(s,r): return s.f(r),s.df(r)

def basis(kind,J,d=7):
    if kind=='leg':
        x,w=L.leggauss(4*J+8); x=.5*(x+1); w=.5*w; P=[];Q=[]
        for j in range(J+1):
            c=np.zeros(2*j+1); c[-1]=np.sqrt(4*j+1); P.append(L.legval(x,c)); Q.append(L.legval(x,L.legder(c)) if j else 0*x)
        P=np.array(P);Q=np.array(Q)
        P0=np.array([np.sqrt(4*j+1)*L.legval(0.,[0]*(2*j)+[1]) for j in range(J+1)])
    else:
        kn=np.concatenate([np.zeros(d),np.linspace(0,1,J+1),np.ones(d)]); nb=J+d
        g,gw=L.leggauss(d+2); e=np.linspace(0,1,J+1)
        x=np.concatenate([.5*(a+b)+.5*(b-a)*g for a,b in zip(e,e[1:])]); w=np.concatenate([.5*(b-a)*gw for a,b in zip(e,e[1:])])
        S=BSpline(kn,np.eye(nb),d); P=S(x).T; Q=S.derivative()(x).T; P0=S(0.)
    M=(P*w)@P.T; D=(Q*w)@Q.T; N=(P*w*x)@Q.T; K=(Q*w*x*x)@Q.T
    k2,V=eigh(D,M); k2[0]=0; V=V*np.sign(P0@V)
    V[:,0]=np.linalg.lstsq(P.T,np.ones(len(x)),rcond=None)[0]
    return np.sqrt(k2),V.T@N@V,V.T@K@V,V
def solve(bed,F,m,J=12,rtol=1e-11,kind='leg',d=7,single=False):
    kn,N,K,V=basis(kind,J,d); n=len(kn); I=np.eye(n); k2=kn**2; NN=N+N.T
    r0,r1,h0,h1=bed.r0,bed.r1,bed.h0,bed.h1
    k=kn/h0; g=jv(1,k*r0); gp=k*jvp(1,k*r0); sc=np.maximum(np.abs(g),np.abs(gp/np.where(k>0,k,1))); g=g/np.where(k>0,sc,1); gp=gp/np.where(k>0,sc,1); g[0]=r0; gp[0]=1; sc[0]=1
    Y0=np.concatenate([np.diag(g),h0*np.diag(r0*gp-F*m*g)])
    if single: Y0=Y0[:,:1]
    nc=Y0.shape[1]
    def rhs(r,y):
        y=y.reshape(2*n,nc); a=y[:n]; b=y[n:]
        h,hp=bed(r); q=hp/h; f=F*m/r
        # B=-r h (q N + f I);  C = r h (q^2 K + f q NN + 1/r^2 - k2/h^2)
        da=b/(r*h)+q*(N@a)+f*a
        db=-r*h*(q*(N.T@da)+f*da)+r*h*(q*q*(K@a)+f*q*(NN@a)+(1/r**2-k2/h**2)[:,None]*a)
        return np.concatenate([da,db]).ravel()
    s=solve_ivp(rhs,(r0,r1),Y0.ravel(),method='DOP853',rtol=rtol,atol=rtol*1e-2)
    Y=s.y[:,-1].reshape(2*n,nc)
    k=kn/h1; kk=np.where(k>0,k,1.); g=hankel1(1,kk*r1); gp=kk*h1vp(1,kk*r1); g[0]=1/r1; gp[0]=-1/r1**2
    nor=np.where(np.arange(n)>0,np.sqrt(2.),1.)
    if single:   # start with uniform tide only; decompose at r1 into incident r, 1/r and internal in+out waves
        a=Y[:n,0]; b=Y[n:,0]/h1; ap=(b+F*m*a)/r1
        A0=(a[0]/r1+ap[0])/2; C0=(a[0]-A0*r1)*r1
        det=2j/(np.pi*r1); gb=np.conj(g); gpb=np.conj(gp)
        # a=u*H+v*conj(H)
        W=g*gpb-gp*gb; u=(a*gpb-ap*gb)/W; v=(g*ap-gp*a)/W
        return dict(A0=A0,C0=C0,u=(u*nor)[1:]/A0,v=(v*nor)[1:]/A0,k=k[1:],nfev=s.nfev)
    S=np.concatenate([np.ones(n),np.full(n,1/(r1*h1))])
    MM=np.block([[Y[:n].astype(complex),-np.diag(g)],[Y[n:],-h1*np.diag(r1*gp-F*m*g)]])*S[:,None]
    rh=np.zeros(2*n,complex); rh[0]=r1; rh[n]=h1*(1-F*m)*r1*S[n]
    cs=np.linalg.norm(MM,axis=0); sol=np.linalg.solve(MM/cs,rh)/cs; cond=np.linalg.cond(MM/cs)
    x=sol[:n]; c=sol[n:]; P=(2/np.pi)*h1*np.abs(c[1:])**2
    return dict(c0=c[0],c=(c*nor)[1:],P=P,Ptot=P.sum(),Popt=2*h1*c[0].imag,xin=x/sc*nor,k=k[1:],nfev=s.nfev,cond=cond)
