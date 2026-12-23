"""Checks of PROOF.md section 8 on random convex sections: the two exact laws, the steps of the proof, and the criterion."""
import sys,numpy as np
from logs import *
bad=0
def rep(ok,s):
    global bad; bad+=not ok; print('PASS' if ok else 'FAIL',s,flush=True)
z=[[],[],[],[],[],[]]; four=0; n=0
for rho in (.05,.15,.3,.45,.7):
    for seed in range(8):
        K=random_section(seed,[3,5,8][seed%3],.9); W=waterlines(K,rho,2048); I=lambda y:y.mean(); dV,mu,m,l,v,w,V,dl=[W[k] for k in ('dV','mu','m','l','v','w','V','dl')]; N=np.sqrt((dV**2).mean()); s,t=(m*np.conj(v)).real,(m*np.conj(w)).real; M=V*v+dV*w; D=lambda y:np.fft.ifft(1j*np.fft.fftfreq(2048,1/2048)*np.fft.fft(y))
        z[0].append(abs(I(dV*mu))/N); z[1].append(abs(I(dV*W['Q']))/N); z[2].append(abs(I(l**3*t))); z[3].append(abs(I(M*(s*mu+l*l))-2/3*I(l*l*s*D(l*s).real*w))); z[4].append(abs(I(l**3*(15*t*t*w+10*s*t*v+5*s*s*w)+3*l**5*w))); z[5].append(max(W['off'],abs(D(V).real-dV).max(),abs(D(dV).real+V-2/3*l**3).max())); n+=1; four+=(np.sign(dV)!=np.sign(np.roll(dV,1))).sum()>=4
for a,b in zip(z,("first law: mean of V' mu","second law: mean of V' Q","step: mean of l^3 tau (27)","step: mean of M (s mu+l^2) (30)","step: cubic boundary identity (28)","m' parallel to w, V' = M.w, V+V'' = (2/3) l^3")): rep(max(a)<2e-9,f'{b}: largest error {max(a):.1e} on {n} sections')
rep(four==n,f'at least four equilibria: {four} of {n} sections')
print('reach of the criterion (Theorem 6) for r = 1 + eps cos(n f), n = 2..6: largest tested eps/eps_convex; steps 0.01')
lo=9
for k in (2,3,4,5,6):
    row=[]
    for rho in (.02,.05,.1,.2,.3,.4,.49):
        last=0.
        for x in (.005,*np.arange(.01,.5,.01)):
            A=np.zeros(k); A[-1]=x/(k*k-1)
            if criterion(waterlines(Section(A,0*A),rho,512)) is None: break
            last=x
        row.append(last)
    lo=min(lo,min(row)); print(f'  n={k}: '+' '.join(f'{x:.3f}' for x in row),flush=True)
rep(lo>0,'criterion holds close to the disc for n = 2..6 at densities 0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.49')
print('test_logs:','ALL PASS' if not bad else f'{bad} FAIL'); sys.exit(bad>0)
