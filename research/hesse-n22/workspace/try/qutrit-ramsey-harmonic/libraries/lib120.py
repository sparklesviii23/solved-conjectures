"""v_84 (clock), v_36 (pair bases eig(P_i-P_j)), v_120 (both) for nine-ray equal-weight frames,
and CMA-ES global minimisation. argv: evals, objective (120|36|84), seed offset."""
import numpy as np,sys,json,warnings
warnings.filterwarnings("ignore")
from coarse import *
from wtau import retract,TR
PAIRS=list(combinations(range(9),2))
def clock_lib(P):
    out=[]
    for t in TR:
        C=P[t[0]]+W**2*P[t[1]]+W*P[t[2]]; u,s,vh=np.linalg.svd(C)
        if s[1]<1e-7: continue
        ev,V=np.linalg.eig(u@vh); Q,_=np.linalg.qr(V); out.append(fine(Q))
    return out
def pair_lib(P):
    out=[]
    for i,j in PAIRS:
        H=P[i]-P[j]; ev,V=np.linalg.eigh(H)
        if ev[2]<1e-9: continue
        out.append(fine(V))
    return out
def values(R,which=("84","36","120")):
    P=projs(R); c=clock_lib(P); p=pair_lib(P); r={}
    if "84" in which: r["84"]=vis_pvm(c,P)
    if "36" in which: r["36"]=vis_pvm(p,P)
    if "120" in which: r["120"]=vis_pvm(c+p,P)
    return r
def hesse():
    f=np.array([0,1,-1])/np.sqrt(2); X=np.roll(np.eye(3),1,axis=0); Z=np.diag([1,W,W*W])
    return np.array([np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b)@f for a in range(3) for b in range(3)])
def load_json(name):
    r=np.array(json.load(open(name))["rays"]); return (r[...,0]+1j*r[...,1]).reshape(9,3)
def start(seed,k):
    rng=np.random.default_rng([seed,k]); g=lambda *s: rng.normal(size=s)+1j*rng.normal(size=s); kind=seed%8
    if kind==0: R=np.load("record_frame.npy")+0.01*g(9,3)
    elif kind==1:
        R=retract(load_json("reducible-best.json")+0.003*g(9,3),it=40000)
        return None if R is None else np.r_[R.real.ravel(),R.imag.ravel()]
    elif kind==2: R=load_json("sub-Hesse-refined.json")+0.01*g(9,3)
    elif kind==3: c=g(6,3); R=c[[0,0,1,1,2,2,3,4,5]]+0.02*g(9,3)        # three pairs
    elif kind==4: R=hesse()+0.15*g(9,3)
    elif kind==5: R=rng.normal(size=(9,3))+0j+1e-3*g(9,3)                # near-real
    elif kind==6: c=g(5,3); R=c[[0,0,0,1,1,2,2,3,4]]+0.02*g(9,3)        # triple cluster + pairs
    else: R=g(9,3)
    R=retract(R)
    return None if R is None else np.r_[R.real.ravel(),R.imag.ravel()]
KINDS=["record two-pair","reducible 2211","three near-double","three pairs","deformed Hesse","near-real","3+2+2 clusters","random"]
OBJ=sys.argv[2] if len(sys.argv)>2 else "120"
def f(x):
    R=retract((x[:27]+1j*x[27:]).reshape(9,3))
    if R is None: return 2.
    v=values(R,(OBJ,))[OBJ]; return v if np.isfinite(v) else 2.
def run(seed):
    import cma
    x0=None
    for k in range(50):
        x0=start(seed,k)
        if x0 is not None: break
    if x0 is None:
        rng=np.random.default_rng(seed); R=retract(rng.normal(size=(9,3))+1j*rng.normal(size=(9,3)))
        x0=np.r_[R.real.ravel(),R.imag.ravel()]
    es=cma.CMAEvolutionStrategy(x0,0.08,{'seed':seed+1,'verbose':-9,'maxfevals':int(sys.argv[1]),'popsize':24}); es.optimize(f)
    return es.result.fbest,es.result.xbest,seed
if __name__=="__main__":
    from multiprocessing import Pool
    off=int(sys.argv[3]) if len(sys.argv)>3 else 0
    with Pool(8) as p: out=p.map(run,range(off,off+8))
    out.sort(key=lambda o:o[0])
    for fv,x,s in out:
        R=retract((x[:27]+1j*x[27:]).reshape(9,3)); r=values(R); G=abs(R.conj()@R.T); np.fill_diagonal(G,0)
        print(OBJ,round(fv,6),"start",KINDS[s%8],"| v84",round(r["84"],6),"v36",round(r["36"],6),"v120",round(r["120"],6),"maxpair",round(G.max(),5),"npairs>.999",int((G>0.999).sum()//2),flush=True)
    np.save("lib120_best_%s_%d.npy"%(OBJ,off),out[0][1])
