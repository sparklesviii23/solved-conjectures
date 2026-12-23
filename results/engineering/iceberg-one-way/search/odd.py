"""maximise min_{0<th<pi} O/sin, O(th)=U(th)-U(th+pi), over convex polygons with a fixed k-th harmonic of edge lengths"""
import sys,numpy as np,time
from f2 import *
from scipy.optimize import linprog
def run(rho,seed,kh,amp,N=36,M=120,iters=40,tmax=6):
    rng=np.random.default_rng(seed); phi=2*np.pi*(np.arange(N)+.5)/N; h_=np.pi*(np.arange(M//2)+.5)/(M//2); th=np.r_[h_,h_+np.pi]; t0=time.time()
    C=np.array([np.cos(phi),np.sin(phi),np.ones(N)]+([np.cos(kh*phi)*2,np.sin(kh*phi)] if kh else [])); rhs=np.array([0,0,N]+([N*amp,0.] if kh else []))
    r=linprog(rng.normal(size=N),A_eq=C,b_eq=rhs,bounds=[(0,3)]*N,method='highs')
    if r.x is None: return None
    a=np.linalg.lstsq(C,rhs,rcond=None)[0]; w=rng.uniform(.1,.6); l=(1-w)*a+w*r.x if a.min()>=0 else r.x
    off=rng.uniform(0,2*np.pi)
    def f(l,o):
        v=polys(l,phi); A,_=props(v); U,dU,L=cap(v,th+o,rho); O=U[...,:M//2]-U[...,M//2:]; return O/np.sqrt(A/np.pi)[...,None]/np.sin(h_)
    F=f(l,off).ravel(); m=F.min(); tr=.1; h=1e-6
    for it in range(iters):
        J=(f(l+h*np.eye(N),off)-F).T/h; Jo=(f(l,off+h).ravel()-F)/h
        A_=np.hstack([-J,-Jo[:,None],np.ones((M//2,1))]); ok=False
        while tr>1e-4 and time.time()-t0<tmax:
            r=linprog(np.r_[np.zeros(N+1),-1],A_ub=A_,b_ub=F,A_eq=np.hstack([C,np.zeros((len(C),2))]),b_eq=rhs-C@l,bounds=[(max(-x,-tr),tr) for x in l]+[(-tr,tr),(None,None)],method='highs')
            if r.x is None: tr/=2; continue
            l2=np.maximum(l+r.x[:N],0); o2=off+r.x[N]; F2=f(l2,o2).ravel(); m2=F2.min()
            if m2>m+1e-8: ok=True; break
            tr/=2.5
        if not ok: break
        l,off,F,m=l2,o2,F2,m2; tr=min(tr*1.6,.3)
        if m>1e-4: break
    return m,off,l,it
if __name__=='__main__':
    rho=float(sys.argv[1]); T=time.time()
    for kh,amp in ((0,0),(2,.4),(3,.4),(3,.8),(4,.5),(5,.6)):
        out=[]
        for s in range(3):
            if time.time()-T>55: break
            r=run(rho,s,kh,amp,tmax=3)
            if r: out.append((r[0],s,r[3])); np.save('odd_%g_%d_%d.npy'%(rho,kh,s),np.r_[r[1],r[2]])
        out.sort(reverse=True); print('rho',rho,'k',kh,amp,' '.join('%.2e(it%d)'%(o[0],o[2]) for o in out),flush=True)
