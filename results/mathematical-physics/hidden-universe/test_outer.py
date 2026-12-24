"""Theorem 3, step 'the outer region is complete': outgoing light rays through outer events, followed back to t=0.
No interpolation: for each point of the ray the equation of its shell is solved from t=0. Two tolerances are compared.
The variable is x with f=f0(1+x^2), which is regular at the neck x=0. Near the horizon the proof gives theta of the order 6m^2."""
import sys, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from concurrent.futures import ProcessPoolExecutor
def model(m,Lam,eps):
    H=1.; q0=(H*H-Lam/3)/2; c=.5*q0; w=.02*q0; F=lambda f:1-2*m/f-2*c*f*f-Lam*f*f/3; f0=brentq(F,m,3*m)
    def prof(f):
        a=m/f**3+c; x=(a-q0)/w; q=q0+w*np.logaddexp(0,x); qp=-3*m/f**4/(1+np.exp(-np.clip(x,-700,700)))
        z=np.clip((f-3*f0)/(eps-3*f0),0,1); return q,qp,H*z*z*(3-2*z),H*6*z*(1-z)/(eps-3*f0)
    return f0,prof
def ray(arg):
    m,Lam,eps,t1,tol=arg; f0,prof=model(m,Lam,eps)
    def shell(f,t):
        q,qp,w,wp=prof(f); e=np.sqrt(max(1+f*f*(w*w-2*q-Lam/3),0)); Y=[1,w,0,0,0,1]
        if t>0:
            hit=lambda t,Y:Y[0]-1e-3; hit.terminal=True
            def g(t,Y): a,ad,y,yd,z,zd=Y; k=2*q/a**3+Lam/3; return [ad,-q/a**2+Lam*a/3,yd,k*y-1/a**2,zd,k*z]
            s=solve_ivp(g,(0,t),Y,method='DOP853',rtol=tol*.01,atol=tol*1e-3,events=hit)
            if s.status==1: return None
            Y=s.y[:,-1]
        a,ad,y,yd,z,zd=Y; return f*a,f*ad,a+f*(y*qp+z*wp),e,q*f**3
    st=dict(th=9.,rat=9.,bad=False,n=0)
    def rhs(s,Y):
        x=Y[0]; st['n']+=1
        if x<=0: st['bad']=True; return [0.]
        S=shell(f0*(1+x*x),t1-s)
        if S is None: st['bad']=True; return [0.]
        return [-S[3]/S[2]/(2*f0*x)]
    s=solve_ivp(rhs,(0,t1),[np.sqrt(eps/f0-1)],method='RK45',rtol=tol,atol=tol*1e-3,max_step=t1/40)
    for tt,x in zip(s.t,s.y[0]):
        S=shell(f0*(1+x*x),t1-tt) if x>0 else None
        if S is None: st['bad']=True; continue
        st['th']=min(st['th'],S[1]+S[3])
        if S[1]<0: st['rat']=min(st['rat'],S[0]/(2*S[4]))
    return m,Lam,eps,t1,tol,not st['bad'],s.y[0][-1],st['th'],st['rat']
if __name__=='__main__':
    J=[(m,L,e,t,tol) for m,L,e in ((1e-3,0.,.3),(3e-3,1.,.4),(1e-2,0.,.6),(1e-2,2.,.6)) for t in (.3,1.,2.9) for tol in (1e-9,1e-10)]
    with ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv)>1 else 4) as P: out=list(P.map(ray,J))
    for a,b in zip(out[::2],out[1::2]):
        ok=a[5] and b[5] and b[7]>0 and b[8]>1 and abs(a[6]/b[6]-1)<1e-3
        print('PASS' if ok else 'FAIL','m=%g Lambda=%g eps=%g, back from the edge at t=%.1f: reaches t=0 at x=%.5e (coarser: %.5e), smallest theta %.2e, smallest R/2M-1 on falling shells %s'%(*b[:4],b[6],a[6],b[7],'%.2e'%(b[8]-1) if b[8]<9 else '(none)'))
