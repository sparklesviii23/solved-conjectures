"""p-fold convex sections that float in every orientation (chord length constant at density rho): continuation in the amplitude,
then the left null vector of the linearised energy map.  f(th)=sum c_n e^{i n th}, n=1 mod p.  d arg f/dth<0 somewhere => a nearby body has two critical points."""
import numpy as np,sys
from scipy.optimize import brentq
def al0(p):
    g=lambda a:np.sin(p*a)*np.cos(a)-p*np.sin(a)*np.cos(p*a); x=np.linspace(.02,np.pi/2-.02,20001); y=g(x); return [brentq(g,x[i],x[i+1]) for i in np.nonzero(y[1:]*y[:-1]<0)[0]]
def chords(a,p,al,M,it=40):
    """equal-area chords; a: cos coefficients of r=1+sum a_j cos(p j f).  th in one period.  returns f1,f2"""
    J=len(a); k=p*np.arange(1,J+1); r=lambda f:1+np.cos(np.multiply.outer(f,k))@a; dr=lambda f:-np.sin(np.multiply.outer(f,k))@(a*k)
    c=np.zeros(2*J*1+1); 
    # antiderivative of r^2/2
    P=np.r_[1,a/2]; full=np.r_[P[:0:-1],P]; sq=np.convolve(full,full); n0=2*J; sq=sq[n0:]; m=p*np.arange(1,2*J+1)
    Ar=lambda f:sq[0]*f/2+np.sin(np.multiply.outer(f,m))@(sq[1:]/m)
    return r,dr,Ar,np.pi*sq[0]
def solve(a,p,rho,M):
    r,dr,Ar,A=chords(a,p,None,M); th=np.arange(M)*2*np.pi/p/M; al=brentq(lambda x:x-np.sin(x)*np.cos(x)-np.pi*rho,0,np.pi); f1,f2=th-al,th+al
    for _ in range(60):
        r1,r2,d1,d2=r(f1),r(f2),dr(f1),dr(f2); sn,cs=np.sin(f2-f1),np.cos(f2-f1)
        e1=Ar(f2)-Ar(f1)-r1*r2*sn/2-rho*A; e2=r1*np.cos(f1-th)-r2*np.cos(f2-th)
        a11=-r1**2/2-d1*r2*sn/2+r1*r2*cs/2; a12=r2**2/2-r1*d2*sn/2-r1*r2*cs/2; a21=d1*np.cos(f1-th)-r1*np.sin(f1-th); a22=-d2*np.cos(f2-th)+r2*np.sin(f2-th); d=a11*a22-a12*a21
        s1,s2=(e1*a22-a12*e2)/d,(a11*e2-a21*e1)/d; f1,f2=f1-s1,f2-s2
        if max(abs(s1).max(),abs(s2).max())<1e-13: break
    p1,p2=r(f1)*np.exp(1j*f1),r(f2)*np.exp(1j*f2); return th,p1,p2,A,r
def resid(z,eps,p,J,M=None):
    M=M or 4*J; a=np.r_[eps,z[:J-1]]; th,p1,p2,A,r=solve(a,p,z[J-1],M); L=abs(p2-p1); return (np.fft.rfft(L)/M).real[1:J+1]
def newton(z,eps,p,J):
    for _ in range(12):
        R=resid(z,eps,p,J); 
        if abs(R).max()<1e-13: return z,abs(R).max()
        Jm=np.array([(resid(z+1e-7*e,eps,p,J)-resid(z-1e-7*e,eps,p,J))/2e-7 for e in np.eye(J)]).T; z=z-np.linalg.solve(Jm,R)
    return z,abs(R).max()
def curv(a,p):
    k=p*np.arange(1,len(a)+1); f=np.linspace(0,2*np.pi/p,2001); C=np.cos(np.outer(f,k)); r=1+C@a; d=-np.sin(np.outer(f,k))@(a*k); dd=-C@(a*k*k); return (r*r+2*d*d-r*dd).min()
def coker(a,p,rho,cls=1,H=14):
    per=64*2; M=per; th,p1,p2,A,r=solve(a,p,rho,M); n=cls+p*np.arange(-H,H+1)
    # columns: density e^{i n f} on the boundary; T_n'n = (p/2pi) int_0^{2pi/p} dth e^{-i n' th} int e^{i n f} [ (h)_+ - rho h ] df
    s=(p1*np.exp(-1j*th)).real; f1=np.unwrap(np.angle(p1)); f2=np.unwrap(np.angle(p2)); f1=th+np.angle(p1*np.exp(-1j*th)); f2=th+np.angle(p2*np.exp(-1j*th))
    xg,wg=np.polynomial.legendre.leggauss(160)
    def arc(lo,hi):
        F=(lo+hi)[:,None]/2+((hi-lo)/2)[:,None]*xg; h=r(F)*np.cos(F-th[:,None])-s[:,None]; W=wg*((hi-lo)/2)[:,None]; return np.array([(np.exp(1j*m*F)*h*W).sum(1) for m in n])
    T=(1-rho)*arc(f1,f2)-rho*arc(f2,f1+2*np.pi); Q=np.array([[(T[j]*np.exp(-1j*m*th)).mean() for j in range(len(n))] for m in n])
    return n,Q,th
def analyse(a,p,rho,cls=1):
    n,Q,th=coker(a,p,rho,cls); Q=Q.real if abs(Q.imag).max()<1e-9*abs(Q).max() else Q
    W=np.diag((abs(n)+1.)**2)@Q  # equilibrate the rows
    u,s,v=np.linalg.svd(W); c=(u[:,-1].conj()@np.diag((abs(n)+1.)**2)); i=np.argmin(abs(n-cls)); c=c/c[i]
    t=np.linspace(0,2*np.pi/p,4001); f=np.exp(-1j*np.outer(t,n))@c.real; fp=(np.exp(-1j*np.outer(t,n))*(-1j*n))@c.real; rate=-(np.conj(f)*fp).imag/abs(f)**2
    return s[-3:],c.real[i-3:i+4],rate.min(),abs(f).min(),abs(c.real[[0,1,-2,-1]]).max()
if __name__=='__main__':
    p=int(sys.argv[1]); J=int(sys.argv[2]) if len(sys.argv)>2 else 8
    for al in al0(p):
        rho=(al-np.sin(al)*np.cos(al))/np.pi; z=np.r_[np.zeros(J-1),rho]; em=1/(p*p-1); 
        for fr in (.05,.2,.4,.6,.8,.9,1.,1.1,1.2,1.3):
            eps=fr*em; z,R=newton(z,eps,p,J); a=np.r_[eps,z[:J-1]]; c=curv(a,p)
            if R>1e-10 or c<0: print('  stop',fr,R,c); break
            sv,cc,rate,mf,tail=analyse(a,p,z[J-1]); print(p,'rho %.5f eps/em %.2f a2/a1 %.3f mincurv %.3f sv %.1e %.1e  c %s  min rate %.4f |f|min %.3f tail %.0e'%(z[J-1],fr,a[1]/a[0],c,sv[-2],sv[-1],np.round(cc,4).tolist(),rate,mf,tail),flush=True)
