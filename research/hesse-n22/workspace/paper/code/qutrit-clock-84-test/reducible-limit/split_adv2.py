"""Minimise the fine 84-clock visibility over pair splittings and small moves of all rays
near a frame with coincident pairs. argv: npy file, eps, evals."""
import numpy as np,sys,cma,warnings
warnings.filterwarnings("ignore")
from wtau import *
x=np.load(sys.argv[1]); R0=retract((x[:27]+1j*x[27:]).reshape(9,3)) if x.ndim==1 else x
G=abs(R0.conj()@R0.T); pairs=[(i,j) for i in range(9) for j in range(i+1,9) if G[i,j]>0.999]
def align(a,b): return b*np.exp(-1j*np.angle(np.vdot(a,b)))
for i,j in pairs: R0[i]=R0[j]=(R0[i]+align(R0[i],R0[j]))/2
R0=retract(R0); EPS=float(sys.argv[2]); k=len(pairs); print("pairs",pairs)
def frame(p):
    d=(p[:3*k]+1j*p[3*k:6*k]).reshape(k,3); m=(p[6*k:6*k+27]+1j*p[6*k+27:]).reshape(9,3)
    R=R0+0.02*m
    for (i,j),dd in zip(pairs,d): R[j]=R[i]   # keep pair merged under the common move
    R=retract(R)
    if R is None: return None
    R=R.copy()
    for (i,j),dd in zip(pairs,d): R[i]=R[i]+EPS*dd; R[j]=R[j]-EPS*dd
    return retract(R)
def f(p):
    R=frame(p)
    if R is None: return 2.
    v=w(R,0)[0]; return v if np.isfinite(v) else 2.
def run(s):
    x0=np.r_[np.random.default_rng(s).normal(size=6*k),np.zeros(54)]
    es=cma.CMAEvolutionStrategy(x0,0.5,{'seed':s+1,'verbose':-9,'maxfevals':int(sys.argv[3]),'popsize':20}); es.optimize(f)
    return es.result.fbest,es.result.xbest
if __name__=="__main__":
    from multiprocessing import Pool
    with Pool(4) as p: out=p.map(run,range(4))
    out.sort(key=lambda o:o[0]); print([round(o[0],6) for o in out])
    R=frame(out[0][1]); P=projs(R)
    sv=[np.linalg.svd(P[t[0]]+W**2*P[t[1]]+W*P[t[2]],compute_uv=False)[-1] for t in TR]
    print("best fine v",out[0][0],"min contrast sv %.2e"%min(sv),"coarse",w(R,0.2),"frame resid %.1e"%abs(P.sum(0)-3*np.eye(3)).max())
    np.save('record_frame.npy',R)
