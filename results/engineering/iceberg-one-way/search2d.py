"""Search for a convex planar body with only two equilibria (one minimum and one maximum of U), section 8 of PROOF.md.
Polygon with fixed normals, edge lengths l >= 0.  Maximise m with U'(theta)/q(theta) >= m, q = sin((theta-o)/2) sin((b-theta+o)/2),
by linear programs with a trust region.  m > 0 would be a candidate counterexample.
kh=0: free search from random shapes.  kh>0: the kh-th harmonic of the edge lengths is fixed to amp, which keeps the shape away from a disc.
usage: search2d.py rho [seconds]"""
import sys,time,numpy as np
from planar import *
from scipy.optimize import linprog
def run(rho,seed,kh,amp,N=36,M=144,iters=40,tmax=4):
    rng=np.random.default_rng(seed); phi=2*np.pi*(np.arange(N)+.5)/N; th=2*np.pi*(np.arange(M)+.5)/M; t0=time.time()
    C=np.array([np.cos(phi),np.sin(phi),np.ones(N)]+([np.cos(kh*phi)*2,np.sin(kh*phi)] if kh else [])); rhs=np.array([0,0,N]+([N*amp,0.] if kh else [])); nc=len(C)
    r=linprog(rng.normal(size=N)*.05,A_eq=C,b_eq=rhs,bounds=[(0,3)]*N,method='highs')
    if r.x is None: return None
    a=np.linalg.lstsq(C,rhs,rcond=None)[0]; w=rng.uniform(0,.5); l=r.x if a.min()<0 else (1-w)*a+w*r.x
    beta=rng.uniform(.5,1.5)*np.pi; off=rng.uniform(0,2*np.pi)
    def f(l): v=polys(l,phi); A,_=props(v); U,dU,L=cap(v,th,rho); return dU/np.sqrt(A/np.pi)[...,None]
    q=lambda o,b:np.sin((th-o)/2)*np.sin((b-(th-o))/2)
    mer=lambda F,o,b:(F/q(o,b)).min(); F=f(l); m=mer(F,off,beta); tr=.1; h=1e-6
    for it in range(iters):
        J=(f(l+h*np.eye(N))-F).T/h; Q=q(off,beta); sg=np.sign(Q); dQb=(q(off,beta+h)-Q)/h; dQo=(q(off+h,beta)-Q)/h
        A_=np.hstack([-(sg[:,None]*J),(sg*dQo*m)[:,None],(sg*dQb*m)[:,None],(sg*Q)[:,None]]); ok=False
        while tr>1e-4 and time.time()-t0<tmax:
            r=linprog(np.r_[np.zeros(N+2),-1],A_ub=A_,b_ub=sg*F,A_eq=np.hstack([C,np.zeros((nc,3))]),b_eq=rhs-C@l,bounds=[(max(-x,-tr),tr) for x in l]+[(-tr,tr),(max(-tr,.05-beta),min(tr,2*np.pi-.05-beta)),(None,None)],method='highs')
            if r.x is None: tr/=2; continue
            l2=np.maximum(l+r.x[:N],0); o2=off+r.x[N]; b2=beta+r.x[N+1]; F2=f(l2); m2=mer(F2,o2,b2)
            if m2>m+1e-9: ok=True; break
            tr/=2.5
        if not ok: break
        l,off,beta,F,m=l2,o2,b2,F2,m2; tr=min(tr*1.6,.3)
        if m>1e-4: break
    return m,np.std(l)
if __name__=='__main__':
    rho=float(sys.argv[1]); T=float(sys.argv[2]) if len(sys.argv)>2 else 50; t0=time.time(); best={}; n=0; s=0; cl=[(0,0),(2,.4),(3,.4),(3,.8),(4,.5),(5,.6)]
    while time.time()-t0<T:
        kh,amp=cl[s%6]; r=run(rho,s//6,kh,amp); s+=1
        if r: n+=1; best[kh,amp]=max(best.get((kh,amp),(-9,0)),r)
    top=max(best.values()); print('PASS' if top[0]<=0 else 'CANDIDATE',f'rho={rho}: {n} runs, largest m = {top[0]:.2e};','; '.join(f'k={k[0]} amp={k[1]}: {v[0]:.1e}' for k,v in sorted(best.items())),flush=True)
