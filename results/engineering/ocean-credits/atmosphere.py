"""Responsive (well-mixed) atmosphere.  The error of separate accounting is the response of the air-sea system to a transfer kappa*Theta from air to sea.
(a) one water column: the sign of the error in the atmosphere does not change.  (b) two surface regions: it can change after some years."""
import numpy as np
from chem import constants, solve_h, state
def rhs_factory(L,vol,kk,ka,M,A_of_t):
    ns=len(ka)
    def f(t,y):
        C,pa=y[:-1],y[-1]; A=A_of_t(t); K0,K1,K2=kk[:3]; h=solve_h(C[:ns],A[:ns],kk); p=C[:ns]*h*h/(h*h+K1*h+K1*K2)/K0; F=ka*(pa-p); d=-L@C; d[:ns]+=F; return np.concatenate([d,[-(F*vol[:ns]).sum()/M]])
    return f
def run(L,vol,T,ka,M,a,yrs,dt):
    from scipy.linalg import expm
    n=len(vol); ns=len(ka); kk=constants(np.array(T,float),np.full(ns,35.)); A0=2.3e-3; E={}
    h=np.logspace(-9.5,-6.5,20001); C0=np.array([np.interp(400e-6,(s:=state(h,A0,[z[i] for z in kk]))['p'],s['C']) for i in range(ns)]); C0=np.concatenate([C0,np.full(n-ns,C0[-1])])
    Eh=expm(-L*dt/2); A=np.full(n,A0)+a; y=np.concatenate([C0,[400e-6]]); out=[]
    for t in range(int(round(yrs/dt))):                                               # RK4; alkalinity is exact
        A1=Eh@A; A2=Eh@A1; f=lambda AA,yy:rhs_factory(L,vol,kk,ka,M,lambda _:AA)(0,yy)
        k1=f(A,y); k2=f(A1,y+dt/2*k1); k3=f(A1,y+dt/2*k2); k4=f(A2,y+dt*k3); y=y+dt/6*(k1+2*k2+2*k3+k4); A=A2; out.append(y[-1])
    return np.array(out)*M
def case(name,L,vol,T,ka,M,x,yrs,dt):
    n=len(vol); e=np.zeros(n); e[0]=x; r0,r1,r2=[run(L,vol,T,ka,M,m*e,yrs,dt) for m in (0,1,2)]; over=-(2*r1-r0-r2); comb=r0-r2; t=np.arange(1,len(r0)+1)*dt; print('  '+name); print('    year  removed from air (combined)  over-count')
    for y in (.5,1,2,5,10,20,yrs): j=int(round(y/dt))-1; print('   %5.1f %20.4e %18.3e'%(y,comb[j],over[j]))
    return over,comb,t
def lap(X,vol): X=np.array(X,float); return (np.diag(X.sum(0))-X)/np.array(vol)[:,None]
if __name__=='__main__':
    o,c,t=case('(a) one column',lap([[0,.05,0],[.05,0,.05],[0,.05,0]],[1,5,20]),np.array([1.,5,20]),[18],np.array([.5]),3.,5e-5,40,.05); print('PASS' if o.min()>0 else 'FAIL','(a) one column: the over-count of the removal from the air stays positive')
    o,c,t=case('(b) two surface regions',lap([[0,0,0],[0,0,3.],[0,3.,0]],[1,1,40]),np.array([1.,1,40]),[18,18],np.array([.5,.5]),3.,5e-5,40,.02)
    i=np.argmax(o<0); print('PASS' if o[0]>0 and o.min()<0 else 'NOTE','(b) two surface regions: the over-count changes sign at year %.1f; smallest value %.1e of the largest %.1e'%(t[i],o.min(),o.max()))
