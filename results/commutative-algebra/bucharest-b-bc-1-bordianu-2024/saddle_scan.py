import numpy as np
from scipy.optimize import brentq, minimize_scalar
def ReP(w,c,ka): return (1-ka)*np.log(abs(w))-ka*np.log(abs(w-1))-(c-ka)*np.log(abs(w*w-w+1))
def saddles(c,ka):
    pm=np.polymul; P1=[1,-1]; Q=[1,-1,1]; W=[1,0]
    p=np.polysub(np.polysub((1-ka)*np.array(pm(P1,Q),float), ka*np.array(pm(W,Q),float)), (c-ka)*np.array(pm(pm([2,-1],W),P1),float))
    return np.roots(p)
def free(c,ka):
    mu=1-c
    return minimize_scalar(lambda t:-mu*np.log(1-t)-ka*np.log(t),bounds=(1e-14,1-1e-14),method='bounded',options={'xatol':1e-14}).fun
def gap(c,ka,mode):
    r=saddles(c,ka)
    cx=[w for w in r if abs(w.imag)>1e-9]
    re=[w.real for w in r if abs(w.imag)<=1e-9 and w.real>1]
    if not cx: return -np.inf
    oc=max(ReP(w,c,ka) for w in cx)
    if mode=='quot':
        if not re: return np.nan
        return oc-min(ReP(w,c,ka) for w in re)
    return oc-free(c,ka)
def worst(c,mode):
    ks=np.linspace(1e-3,c-1e-3,2000); v=np.array([gap(c,k,mode) for k in ks]); v=np.nan_to_num(v,nan=-np.inf)
    i=int(np.argmax(v)); return v[i],ks[i]
for mode in ('ideal','quot'):
    for c in np.arange(0.35,0.95,0.05): print(mode,round(c,2),'%.5f at ka=%.4f'%worst(c,mode))
print('---- restricted kappa >= 0.05')
def worst2(c,mode,k0=0.05):
    ks=np.linspace(k0,c-1e-4,4000); v=np.array([gap(c,k,mode) for k in ks]); v=np.nan_to_num(v,nan=-1e9,neginf=-1e9)
    i=int(np.argmax(v)); return v[i],ks[i]
for mode,cs in (('ideal',np.arange(0.76,0.81,0.005)),('quot',np.arange(0.40,0.50,0.01))):
    for c in cs: print(mode,round(c,3),'%.6f at ka=%.4f'%worst2(c,mode))
