"""Target each library separately and check the LP dual against its native bases."""
import json, sys
from pathlib import Path
from multiprocessing import Pool
import numpy as np

here=Path(__file__).resolve().parent
src=here.parent/'qutrit-clock-84-test'/'search'
sys.path.insert(0,str(src))
import adversarial as a
for dim in range(1,10):
    a.MAPPING_CACHE[36,dim]=a.mapping(36,dim)

def evaluate(R, mode):
    P=a.outer(R)
    B=np.linalg.eigh(P[a.PAIRS[:,0]]-P[a.PAIRS[:,1]])[1]
    if mode=='joined':
        C,s,g=a.clock_bases(P)
        if s.min()<1e-13 or g.min()<1e-8:
            return None
        B=np.concatenate([B,C])
    v,W,_=a.lp(P,B)
    cross=a.dual_value(P,B,W)[0]
    if abs(v-cross)>1e-6:
        return None
    return v,W

def sweep(job):
    seed,mode=job
    rng=np.random.default_rng(8401+seed)
    files=['reducible-best','lowest-numerical','stable-partition-sub-Hesse','sub-Hesse-refined']
    if seed<len(files):
        raw=np.array(json.loads((src/(files[seed]+'.json')).read_text())['rays'])
        R=a.project(raw[...,0]+1j*raw[...,1])
    elif seed==4:
        R=np.load(src.parent/'reducible-limit'/'record_frame.npy')
    elif seed==5:
        R=a.perturb(a.hesse(0.),rng,.001,False)
    elif seed==6:
        R=a.combine(rng,8)
    else:
        R=a.project(a.random_array(rng,(9,3),False))
    best=2.; count=0
    for i in range(80):
        trial=R if i==0 else a.perturb(R,rng,10**rng.uniform(-4,-.8),False)
        if trial is None: continue
        try: out=evaluate(trial,mode)
        except (RuntimeError,np.linalg.LinAlgError):continue
        if out is None: continue
        count+=1
        if out[0]<best:
            best,W=out; R=trial.copy()
    return dict(seed=seed,mode=mode,count=count,v=best,rays=a.complex_data(R),dual_cost=a.complex_data(W))

if __name__=='__main__':
    with Pool(6) as pool:
        for result in pool.imap_unordered(sweep,[(s,k) for s in range(10) for k in ('pair','joined')]):
            (here/f"{result['mode']}-{result['seed']}.json").write_text(json.dumps(result,separators=(',',':')))
            print(result['mode'],result['seed'],result['count'],result['v'],flush=True)
