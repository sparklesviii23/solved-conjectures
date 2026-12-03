"""At the two-coincident-pair frame: minimise the fine 84-clock visibility over the
splitting directions of the two pairs, at fixed small scale."""
import numpy as np,sys,cma,warnings
warnings.filterwarnings("ignore")
from wtau import *
x=np.load('gsearch_best_0.2_0.npy'); R0=retract((x[:27]+1j*x[27:]).reshape(9,3))
def align(a,b): return b*np.exp(-1j*np.angle(np.vdot(a,b)))
R0[8]=R0[2]=(R0[2]+align(R0[2],R0[8]))/2; R0[7]=R0[6]=(R0[6]+align(R0[6],R0[7]))/2
R0=retract(R0); print("merged coarse",w(R0,0.2))
EPS=float(sys.argv[1])
def frame(p):
    R=R0.copy(); d=(p[:6]+1j*p[6:]).reshape(2,3)
    R[8]=R[8]+EPS*d[0]; R[2]=R[2]-EPS*d[0]; R[7]=R[7]+EPS*d[1]; R[6]=R[6]-EPS*d[1]
    return retract(R)
def f(p):
    R=frame(p)
    if R is None: return 2.
    v=w(R,0)[0]; return v if np.isfinite(v) else 2.
best=(9,None)
for s in range(2):
    es=cma.CMAEvolutionStrategy(np.random.default_rng(s).normal(size=12),0.7,{'seed':s+1,'verbose':-9,'maxfevals':1200,'popsize':12}); es.optimize(f)
    print("seed",s,es.result.fbest); 
    if es.result.fbest<best[0]: best=(es.result.fbest,es.result.xbest)
R=frame(best[1]); P=projs(R)
ms=min(np.linalg.svd(P[t[0]]+W**2*P[t[1]]+W*P[t[2]],compute_uv=False)[-1] for t in TR)
print("best fine v",best[0],"min contrast sv %.2e"%ms,"coarse there",w(R,0.2))
np.save('split_adv_best.npy',R)
