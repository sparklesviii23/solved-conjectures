"""Floating energy of a smooth convex body given by its support function h = 1 + sum c[n,m] Pn^m(z) cos(m phi) (max |Pn^m| scaled to 1).
U_rho(v) = (B-G).v,  v = unit vector pointing down in the body frame; stable floating positions = minima of U.
All volume integrals are surface integrals (divergence theorem) with Gauss-Legendre x trapezoid nodes."""
import numpy as np
from scipy.special import lpmv
class Body:
    def __init__(s,nm,nz=64,np_=128):
        s.nm=nm; z,w=np.polynomial.legendre.leggauss(nz); ph=(np.arange(np_)+.5)*2*np.pi/np_; Z,P=np.meshgrid(z,ph,indexing='ij'); s.w=np.repeat(w,np_)*2*np.pi/np_
        s.z,s.p=Z.ravel(),P.ravel(); s.H=s.tab(s.z,s.p)
    def tab(s,z,p):
        """for each basis function: value, h_t, h_p/sin, and the 3 entries of Hess+h in the frame (e_theta,e_phi)"""
        S=np.sqrt(1-z*z); L=[]
        for n,m in s.nm:
            k=1/np.abs(lpmv(m,n,np.linspace(-1,1,2001))).max(); q=lpmv(m,n,z)*k; q1=lpmv(m,n-1,z)*k if n-1>=m else 0*z
            d=(n*z*q-(n+m)*q1)/S; dd=-z/S*d-(n*(n+1)-m*m/S**2)*q; c,si=np.cos(m*p),np.sin(m*p)
            L.append([q*c,d*c,-m*q*si/S,(dd+q)*c,((z/S)*d-m*m*q/S**2+q)*c,(-m*d+m*z/S*q)*si/S])
        return np.array(L).transpose(1,2,0)         # (6,pts,coef)
    def geom(s,c,T=None,z=None,p=None):
        T=s.H if T is None else T; z=s.z if z is None else z; p=s.p if p is None else p; S=np.sqrt(1-z*z)
        q=T@c; h=1+q[0]; er=np.c_[S*np.cos(p),S*np.sin(p),z]; et=np.c_[z*np.cos(p),z*np.sin(p),-S]; ep=np.c_[-np.sin(p),np.cos(p),0*p]
        x=h[:,None]*er+q[1][:,None]*et+q[2][:,None]*ep; a,b,d=q[3]+1,q[4]+1,q[5]; return x,er,a*b-d*d,(a,b,d)
    def floatU(s,c,V,rho,chunk=400):
        """returns volume, U, grad (B-G projected), cap plane t; V: (k,3) unit vectors"""
        x,er,J,_=s.geom(c); A=(s.w*J)[:,None]*er; vol=(x*A).sum()/3; G=np.array([(x[:,i]**2/2*A[:,i]).sum() for i in range(3)])/vol
        U=[];g=[];t_=[]
        for V0 in np.array_split(V,max(1,len(V)//chunk)):
            X=V0@x.T; N=V0@A.T; t=np.full(len(V0),1-2*rho) if rho>.3 else np.full(len(V0),.6)
            lo,hi=X.min(1),X.max(1)
            for it in range(60):
                d=np.maximum(X-t[:,None],0); f=(d*N).sum(1)-rho*vol; fp=-((X>t[:,None])*N).sum(1); lo=np.where(f>0,t,lo); hi=np.where(f<=0,t,hi)
                t2=t-f/fp; t2=np.where((t2>lo)&(t2<hi),t2,(lo+hi)/2); 
                if np.abs(t2-t).max()<1e-14: break
                t=t2
            d=np.maximum(X-t[:,None],0); B=((d*N)@x-(d*d/2)@A)/(rho*vol); D=B-G; u=(D*V0).sum(1); U.append(u); g.append(D-u[:,None]*V0); t_.append(t)
        return vol,np.concatenate(U),np.concatenate(g),np.concatenate(t_)
def dirs(th,ph): S=np.sin(th); return np.c_[S*np.cos(ph),S*np.sin(ph),np.cos(th)]
