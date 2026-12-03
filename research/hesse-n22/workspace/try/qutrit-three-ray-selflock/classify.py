from triple import solve
from itertools import combinations
from concurrent.futures import ProcessPoolExecutor
import numpy as np,json
T=list(combinations(range(7),3))
def check(item):
    k,i,q=item;a=q[T,:];u,_,v=np.linalg.svd(a,full_matrices=False)
    score=1-3*(1-abs(((u@v).conj()*a).sum(-1))**2).max(-1)
    result=[]
    for anch in (True,False):
        best=-9.
        # Full optimum is needed on survivors and on possible stage minima only.
        if not anch and max(score)>=.75:result.append(None);continue
        for t in np.argsort(-score):
            best=max(best,solve(a[t],anch))
            if best>=.75:break
        result.append(float(best) if best<.75 else None)
    return [k,i,*result]
if __name__=='__main__':
    z=np.load('scan.npz');r=z['r'];v=z['scores']
    tasks=[(k,i,q) for k,s in enumerate(r) for i,q in enumerate(s) if (k==0 or v[k,i]<.75 or k==2)]
    with ProcessPoolExecutor(5) as pool,open('classified.jsonl','w') as f:
        for x in pool.map(check,tasks,chunksize=4):print(json.dumps(x),file=f,flush=True)
