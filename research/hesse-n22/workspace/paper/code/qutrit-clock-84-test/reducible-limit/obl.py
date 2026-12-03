import numpy as np,sys,cma,warnings
warnings.filterwarnings("ignore")
from coarse import *
sys_argv=sys.argv[:]; sys.argv=['x','1','2211']
import ideal3 as I
sys.argv=sys_argv
from multiprocessing import Pool
MULT=tuple(int(c) for c in sys.argv[2])
def build(x,mult,clean=True):
    npt=len(mult); pts=I.points(x,mult)
    if pts is None: return None
    d=[I.ray(v) for v in pts]
    for i,j in combinations(range(npt),2):
        if abs(np.vdot(d[i],d[j]))>1-1e-7: return None
    e3=np.array([0,0,1.+0j]); rays=[e3]*3; first=[]
    for m,r in zip(mult,d): first.append(len(rays)); rays+=[r]*m
    P=projs(np.array(rays)); lib=[]
    for i,j in combinations(first,2): lib.append(fine(clock_basis(P,0,i,j)[0]))
    if clean:
        for t in combinations(first,3): lib.append(fine(I.plane_basis(P,t)))
    for psi in d: lib.append(coarse(psi))            # (E,E',x): psi_x fixed
    for a in range(npt):
        if mult[a]<2: continue
        for xx in range(npt):
            if xx==a: continue
            H=(pr(d[xx])-pr(d[a]))[:2,:2]; w,V=np.linalg.eigh(H)
            lib.append(coarse(np.append(V[:,1],0)))  # (a,a',x): u_+ fixed
    lib.append(coarse(e3))                            # (a,a',E): e3 fixed
    return P,lib,pts
def f(x):
    r=build(x,MULT,CLEAN)
    if r is None: return 2.
    v=vis_pvm(r[1],r[0]); return v if np.isfinite(v) else 2.
CLEAN=not(len(sys.argv)>3 and sys.argv[3]=="noclean")
def run(seed):
    rng=np.random.default_rng(seed); N=2*(len(MULT)-2)+1
    for _ in range(1000):
        x0=rng.uniform(0,2*np.pi,N)
        if build(x0,MULT) is not None: break
    es=cma.CMAEvolutionStrategy(x0,0.5,{'seed':seed+1,'verbose':-9,'maxfevals':int(sys.argv[1])}); es.optimize(f)
    return es.result.fbest,es.result.xbest
if __name__=="__main__":
    with Pool(11) as p: out=p.map(run,range(22))
    out.sort(key=lambda o:o[0]); print([round(o[0],6) for o in out[:6]])
    print(np.round(build(out[0][1],MULT)[2],4).tolist())
    np.save('obl_%s_%s.npy'%(sys.argv[2],CLEAN),out[0][1])
