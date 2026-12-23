"""Planar sections (logs).  r(f)=1+sum A_n cos nf + B_n sin nf.  Waterline chords of area rho*A, moment of the cap, the energy V and its derivative,
half chord l, midpoint m, m'=mu w, and the vector Q=mu m+(l^2+(l^2)'')v+(3/2)(l^2)'w of PROOF.md, section 8 (origin at the centroid)."""
import numpy as np
from scipy.optimize import brentq
xg,wg=np.polynomial.legendre.leggauss(120)
class Section:
    def __init__(s,A,B):
        s.A,s.B=np.array(A,float),np.array(B,float); H=s.H=len(s.A); s.n=np.arange(1,H+1); c=np.r_[(s.A+1j*s.B)[::-1]/2,1,(s.A-1j*s.B)/2]; s.sq=np.convolve(c,c); s.area=np.pi*s.sq[2*H].real; s.G=2*np.pi/3*np.convolve(s.sq,c)[3*H-1]/s.area
    def r(s,f): q=np.multiply.outer(f,s.n); return 1+np.cos(q)@s.A+np.sin(q)@s.B
    def dr(s,f): q=np.multiply.outer(f,s.n); return -np.sin(q)@(s.A*s.n)+np.cos(q)@(s.B*s.n)
    def curvature(s,f): q=np.multiply.outer(f,s.n); r,d=s.r(f),s.dr(f); return r*r+2*d*d+r*(np.cos(q)@(s.A*s.n**2)+np.sin(q)@(s.B*s.n**2))
    def sector(s,f): k=np.arange(1,2*s.H+1); return s.sq[2*s.H].real*f/2+(np.exp(1j*np.multiply.outer(f,k))@(s.sq[2*s.H+1:]/(1j*k))).real
def random_section(seed,H,part):
    """convex section at the fraction `part` of the largest amplitude that keeps it convex"""
    g=np.random.default_rng(seed); n=np.arange(1,H+1); A,B=g.normal(size=H)/n**2,g.normal(size=H)/n**2; A[0]=B[0]=0; lo,hi=0,3.; f=np.linspace(0,2*np.pi,2000)
    for _ in range(40):
        c=(lo+hi)/2; K=Section(c*A,c*B); lo,hi=(c,hi) if K.curvature(f).min()>0 and K.r(f).min()>.05 else (lo,c)
    return Section(part*lo*A,part*lo*B)
def waterlines(K,rho,M=1024):
    th=np.arange(M)*2*np.pi/M; al=brentq(lambda x:x-np.sin(x)*np.cos(x)-np.pi*rho,0,np.pi); f1,f2=th-al,th+al
    for _ in range(60):
        r1,r2,d1,d2=K.r(f1),K.r(f2),K.dr(f1),K.dr(f2); sn,cs=np.sin(f2-f1),np.cos(f2-f1); e1=K.sector(f2)-K.sector(f1)-r1*r2*sn/2-rho*K.area; e2=r1*np.cos(f1-th)-r2*np.cos(f2-th)
        a11=-r1**2/2-d1*r2*sn/2+r1*r2*cs/2; a12=r2**2/2-r1*d2*sn/2-r1*r2*cs/2; a21=d1*np.cos(f1-th)-r1*np.sin(f1-th); a22=-d2*np.cos(f2-th)+r2*np.sin(f2-th); d=a11*a22-a12*a21; s1,s2=(e1*a22-a12*e2)/d,(a11*e2-a21*e1)/d; f1,f2=f1-s1,f2-s2
        if max(abs(s1).max(),abs(s2).max())<1e-13: break
    F=(f1+f2)[:,None]/2+((f2-f1)/2)[:,None]*xg; R=K.r(F); mom=(R**3*np.exp(1j*F)*wg).sum(1)*(f2-f1)/6-(r1*np.exp(1j*f1)+r2*np.exp(1j*f2))/6*r1*r2*np.sin(f2-f1)-rho*K.area*K.G
    v=np.exp(1j*th); w=1j*v; D=lambda y:np.fft.ifft(1j*np.fft.fftfreq(M,1/M)*np.fft.fft(y)); p,q=r1*np.exp(1j*f1)-K.G,r2*np.exp(1j*f2)-K.G; m=(p+q)/2; l=((q-p)*np.conj(w)).real/2; dm=D(m); e=l*l; e1=D(e).real; e2=D(D(e)).real; mu=(dm*np.conj(w)).real
    return dict(th=th,v=v,w=w,V=(mom*np.conj(v)).real,dV=(mom*np.conj(w)).real,l=l,m=m,mu=mu,off=abs((dm*np.conj(v)).real).max(),Q=mu*m+(e+e2)*v+1.5*e1*w,dl=D(l).real)
def convex_curve(z):
    d=np.roll(z,-1)-z; t=np.angle(np.roll(d,-1)/d); return t.min()>0 and abs(t.sum()-2*np.pi)<1e-6
def criterion(W):
    """is Q/(a+b mu) a strictly convex closed curve for one of the tested pairs (a,b)?"""
    for b in np.linspace(0,1,11):
        for sg in ((1,) if b==0 else (1,-1)):
            k=(1-b)+sg*b*W['mu']/abs(W['mu']).mean()
            if k.min()>1e-3 and convex_curve(W['Q'][::2]/k[::2]): return round(sg*b,2)
    return None
