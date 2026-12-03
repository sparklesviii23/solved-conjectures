import numpy as np,sys,cma
from core import *
from ideal import *
from multiprocessing import Pool
def mix(up,um,k,th,ch):
    return np.stack([up,np.cos(th)*um+np.exp(1j*ch)*np.sin(th)*k,-np.exp(-1j*ch)*np.sin(th)*um+np.cos(th)*k],axis=1)
def perp2(psi): return np.array([-psi[1].conj(),psi[0].conj(),0])
def lib_all(x,parts="abcd"):
    c=0.25+0.24*np.tanh(x[0]); phi=x[1]
    P,lib,rays=fixed_lib(c,phi)
    e3=np.array([0,0,1.+0j]); d=[rays[3],rays[5],rays[7],rays[8]]
    p=x[2:];n=0
    if 'a' in parts:
        for psi in d:
            lib.append(mix(psi,e3,perp2(psi),p[n],p[n+1]));n+=2
    else: n+=8
    if 'b' in parts:
        for a in (0,1):
            for xx in range(4):
                if xx==a: continue
                H=(np.outer(d[xx],d[xx].conj())-np.outer(d[a],d[a].conj()))[:2,:2]
                w,V=np.linalg.eigh(H)
                um=np.append(V[:,0],0);up=np.append(V[:,1],0)
                lib.append(mix(up,um,e3,p[n],p[n+1]));n+=2
    else: n+=12
    if 'c' in parts:
        for a in (0,1):
            lib.append(mix(e3,d[a],perp2(d[a]),p[n],p[n+1]));n+=2
    else: n+=4
    if 'd' in parts:
        G=(p[n:n+9]+1j*p[n+9:n+18]).reshape(3,3); Q,_=np.linalg.qr(G); lib.append(Q)
    return P,lib
def f(x):
    P,lib=lib_all(x,PARTS)
    v=vis(lib,P)
    return v if np.isfinite(v) else 2.
PARTS=sys.argv[2] if len(sys.argv)>2 else "abcd"
def run(seed):
    rng=np.random.default_rng(seed)
    x0=rng.normal(size=44)*np.r_[0.5,1,np.full(42,2.)]
    es=cma.CMAEvolutionStrategy(x0,0.7,{'seed':seed+1,'verbose':-9,'maxfevals':int(sys.argv[1]),'popsize':24})
    es.optimize(f)
    return es.result.fbest,es.result.xbest
if __name__=="__main__":
    with Pool(11) as p: out=p.map(run,range(11))
    out.sort(key=lambda o:o[0])
    for fv,x in out: print(fv,0.25+0.24*np.tanh(x[0]),x[1]%np.pi)
    np.save('ideal_best_%s.npy'%PARTS,out[0][1])
