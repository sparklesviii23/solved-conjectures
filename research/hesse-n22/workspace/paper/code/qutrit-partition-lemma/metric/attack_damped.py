from multiprocessing import Pool
import gzip,json,sys
import numpy as np
from damped import run_frame,here
sys.path.insert(0,str(here.parents[1]/'qutrit-clock-84-test'/'search'))
import adversarial as a

def score(R):
    margins,_=run_frame(R,limit=2,probe_two=True)
    return max(margins),margins
def walk(item):
    seed,name,R=item
    rng=np.random.default_rng(99101+seed);v,ms=score(R);count=1
    real=max(abs(R.imag.ravel()))<1e-8
    if real:
        R=R.real
    for _ in range(80):
        Q=a.perturb(R,rng,10**rng.uniform(-3,-.55),real)
        if Q is None:continue
        val,m=score(Q);count+=1
        if val<v:R,v,ms=Q,val,m
    third,steps=run_frame(R)
    return dict(seed=seed,name=name,rays=np.stack((R.real,R.imag),axis=-1).tolist(),
                margin=v,two=ms,full_sequence=third,steps=steps,count=count)
def run():
    tested=json.loads(gzip.decompress((here/'damped-scout.json.gz').read_bytes()))
    selected=sorted([r for r in tested if len(r['slacks'])==2],key=lambda z:z['slacks'][-1])[:18]
    allr={}
    for kind in ('scout','descent'):
        with gzip.open(here.parent/'search'/f'{kind}.jsonl.gz','rt') as lines:
            for line in lines:
                z=json.loads(line);x=np.array(z['rays']);allr[kind,z['name']]=x[...,0]+1j*x[...,1]
    jobs=[(i,r['name'],allr[r['kind'],r['name']]) for i,r in enumerate(selected)]
    with Pool(5) as pool:
        res=list(pool.imap_unordered(walk,jobs))
    res.sort(key=lambda z:z['margin'])
    (here/'two-step-attacks.json.gz').write_bytes(gzip.compress(json.dumps(res,separators=(',',':')).encode(),mtime=0))
    print(sum(z['count'] for z in res),sum(z['margin']<0 for z in res),res[0]['margin'],res[0]['two'],res[0]['full_sequence'])
if __name__=='__main__':run()
