"""Global CMA-ES minimisation of w_tau over the nine-ray frame space."""
import numpy as np,sys,cma,json,warnings
warnings.filterwarnings("ignore")
from wtau import *
from multiprocessing import Pool
TAU=float(sys.argv[2])
START=sys.argv[6] if len(sys.argv)>6 else 'gsearch_best_0.2_0.npy'
KIND=int(sys.argv[4]) if len(sys.argv)>4 else -1
SIG=float(sys.argv[5]) if len(sys.argv)>5 else 0.15
def toR(x): return retract((x[:27]+1j*x[27:]).reshape(9,3))
def f(x):
    R=toR(x)
    if R is None: return 2.
    v,_=w(R,TAU); return v if np.isfinite(v) else 2.
def start(seed):
    for k in range(50):
        x=start1(seed,k)
        if x is not None: return x
def start1(seed,k):
    rng=np.random.default_rng([seed,k]); kind=KIND if KIND>=0 else seed%4
    g=lambda *s: rng.normal(size=s)+1j*rng.normal(size=s)
    if kind==0: R=g(9,3)
    elif kind==1:   # near reducible
        R=np.zeros((9,3),complex); R[:3,2]=1; R[3:,:2]=g(6,2); R+=0.05*g(9,3)
    elif kind==2:   # clusters with random multiplicities
        k=rng.integers(4,8); c=g(k,3); R=c[np.r_[np.arange(k),rng.integers(0,k,9-k)]]+0.05*g(9,3)
    elif kind==4:
        x=np.load(START); R=(x[:27]+1j*x[27:]).reshape(9,3)+0.03*g(9,3)
    else:
        d=json.load(open("../search/lowest-numerical.json")); r=np.array(d["rays"]); R=(r[...,0]+1j*r[...,1]).reshape(9,3)+0.02*g(9,3)
    R=retract(R)
    if R is None: return None
    return np.r_[R.real.ravel(),R.imag.ravel()]
def run(seed):
    x0=start(seed)
    es=cma.CMAEvolutionStrategy(x0,SIG,{'seed':seed+1,'verbose':-9,'maxfevals':int(sys.argv[1]),'popsize':28}); es.optimize(f)
    return es.result.fbest,es.result.xbest,seed%4
if __name__=="__main__":
    off=int(sys.argv[3]) if len(sys.argv)>3 else 0
    with Pool(11) as p: out=p.map(run,range(off,off+11))
    out.sort(key=lambda o:o[0])
    for fv,x,k in out:
        R=toR(x); P,lib,nc=pvms(R,TAU); G=abs(R.conj()@R.T); np.fill_diagonal(G,0)
        print(round(fv,6),"kind",k,"coarsened",nc,"v_fine",round(w(R,0)[0],6),"maxpair",round(G.max(),4),"axis-like",np.round(np.sort(np.linalg.eigvalsh(sum(P[i] for i in np.argsort(-G.max(1))[:3])))[-1],3))
    np.save('gsearch_best_%s_%d.npy'%(sys.argv[2],off),out[0][1])
