"""CMA-ES minimum of the two-pair limit model. argv: evals, mode (coupled|coarse|fixed), seed offset."""
import numpy as np,sys,cma,warnings
warnings.filterwarnings("ignore")
from coupled import *
from multiprocessing import Pool
MODE=sys.argv[2]
def f(x):
    r=model(x,MODE)
    if r is None: return 2.
    v=vis_pvm(r[1],r[0]); return v if np.isfinite(v) else 2.
def record_start(rng):
    R=np.load('record_frame.npy')
    al=lambda a,b: b*np.exp(-1j*np.angle(np.vdot(a,b)))
    p1=(R[2]+al(R[2],R[8]))/2; d1=R[2]-al(R[2],R[8]); p2=(R[6]+al(R[6],R[7]))/2; d2=R[6]-al(R[6],R[7])
    r7=np.vstack([p1,p2,R[[0,1,3,4,5]]]); dd=np.vstack([d1/np.linalg.norm(d1),d2/np.linalg.norm(d2)])
    return np.r_[r7.real.ravel(),r7.imag.ravel(),dd.real.ravel(),dd.imag.ravel()]
def run(seed):
    rng=np.random.default_rng(seed)
    if seed%2==0: x0=record_start(rng)+0.01*rng.normal(size=54); sig=0.05
    else:
        while True:
            x0=rng.normal(size=54)
            if model(x0) is not None: break
        sig=0.3
    es=cma.CMAEvolutionStrategy(x0,sig,{'seed':seed+1,'verbose':-9,'maxfevals':int(sys.argv[1]),'popsize':28}); es.optimize(f)
    return es.result.fbest,es.result.xbest,seed
if __name__=="__main__":
    off=int(sys.argv[3]) if len(sys.argv)>3 else 0
    with Pool(11) as p: out=p.map(run,range(off,off+11))
    out.sort(key=lambda o:o[0])
    for fv,x,s in out:
        P,lib,R,ds,mm=model(x,"coupled")
        print(round(fv,6),"start","record" if s%2==0 else "random","min m",round(mm,4),"coupled",round(vis_pvm(lib,P),6),"coarse",round(vis_pvm(model(x,"coarse")[1],P),6),"fixed",round(vis_pvm(model(x,"fixed")[1],P),6))
    np.save('coupled_best_%s_%d.npy'%(MODE,off),out[0][1])
