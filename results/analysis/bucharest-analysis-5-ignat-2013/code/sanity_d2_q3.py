# d=2 check: u_t = J*u - u + G*f(u) - f(u); report (1+t)*||u||_inf.
import numpy as np, sys
L,dx=160.0,0.5; n=int(L/dx)
x=(np.arange(n)-n//2)*dx; X,Y=np.meshgrid(x,x,indexing='ij'); R=np.hypot(X,Y)
# J ~ |z|^{-1} on unit disc (unbounded, integrable in 2D), cell-sampled with subgrid averaging
sub=8; off=(np.arange(sub)+0.5)/sub-0.5
J=np.zeros((n,n))
for a in off:
    for b in off:
        rr=np.hypot(X+a*dx,Y+b*dx); J+=np.where(rr<=1,1/rr,0)
J/=J.sum()*dx*dx
G=np.where((X>=0)&(X<=3)&(Y>=-0.5)&(Y<=2),1.0,0.0); G/=G.sum()*dx*dx
Jh=np.fft.fft2(np.fft.ifftshift(J))*dx*dx; Gh=np.fft.fft2(np.fft.ifftshift(G))*dx*dx
cv=lambda kh,v: np.real(np.fft.ifft2(kh*np.fft.fft2(v)))
rng=np.random.default_rng(0)
phi=3*np.exp(-((X-2)**2+Y**2)/4)-1.5*np.exp(-((X+3)**2+(Y-2)**2)/2)
phi+=np.where(R<0.8,25.0,0.0)  # tall spike
phi+=0.5*rng.standard_normal((n,n))*(R<6)
def run(q,T,dt0=0.05):
    u=phi.copy()
    def F(u):
        if q is None: return cv(Jh,u)-u
        f=np.abs(u)**(q-1)*u
        return cv(Jh,u)-u+cv(Gh,f)-f
    t=0.0; marks=[1,10,50,100,200,400,800]; out=[]
    while t<T-1e-9:
        dt=dt0 if q is None else min(dt0,0.5/(q*np.abs(u).max()**(q-1)+2))
        k1=F(u);k2=F(u+dt/2*k1);k3=F(u+dt/2*k2);k4=F(u+dt*k3)
        u=u+dt/6*(k1+2*k2+2*k3+k4); t+=dt
        if marks and t>=marks[0]-1e-9:
            marks.pop(0); out.append((round(t),(1+t)*np.abs(u).max(),np.abs(u).sum()*dx*dx,np.abs(u[0]).max()+np.abs(u[:,0]).max()))
    return out
for q in [3.0]:
    o=run(q,800 if q in (1.2,None) else 400)
    print("q=",q)
    for row in o: print("  t=%4d (1+t)|u|inf=%.4f  |u|_1=%.4f edge=%.1e"%row); sys.stdout.flush()
