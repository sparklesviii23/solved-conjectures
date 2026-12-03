"""Reproducible stratified multi-start search over rays, weights and supported costs."""
from cpu_descent import *
from concurrent.futures import ProcessPoolExecutor
from tempfile import TemporaryDirectory

def pick():
    stored=json.loads((OLD/'seeds.json').read_text())
    first=json.loads((OLD/'quadratic-test.json').read_text())
    base=[v['geometry'] for v in first.values()]
    base+=stored[:17]
    rng=np.random.default_rng(705204)
    for prefix in ('whiten-3-','whiten-4-','whiten-5-','whiten-6-','whiten-7-','hesse-perturb','cyclic-','cluster-'):
        rows=[r for r in stored if r['name'].startswith(prefix)]
        ids=rng.choice(len(rows),size=min(2,len(rows)),replace=False)
        base.extend(rows[i] for i in ids)
    # Break arbitrary SVD completions in exactly degenerate geometries by a
    # seeded complex perturbation. Restore the inherited conditioning witness.
    for i,c in enumerate(base):
        r=unpack(c['r']);w=np.array(c['weights'])
        sv=np.linalg.svd(r[T],compute_uv=False)
        if sv[:,-1].min()>5e-5:continue
        r=r+.001*(rng.normal(size=r.shape)+1j*rng.normal(size=r.shape))
        r/=np.linalg.norm(r,axis=1,keepdims=True)
        e,u=np.linalg.eigh(np.einsum('i,ij,ik->jk',w,r,r.conj()))
        m=(u*np.sqrt(np.maximum(e,e[-1]/(2-1e-8))/e))@u.conj().T
        r=r@m.T;n=np.linalg.norm(r,axis=1);r/=n[:,None];w=w*n*n;w/=w.sum()
        base[i]=dict(r=[r.real.tolist(),r.imag.tolist()],weights=w.tolist(),name=c['name']+'-perturb')
    return base

def worker(job):
    idx,case,path,iters=job
    try:
        descend(case,iters,idx,path); rec=json.loads(path.read_text())
        return rec
    except Exception as e:
        return dict(start=case['name'],error=repr(e))

if __name__=='__main__':
    args=argparse.ArgumentParser();args.add_argument('--iters',type=int,default=200);args.add_argument('--workers',type=int,default=3)
    opt=args.parse_args();cases=pick()
    with TemporaryDirectory() as td, ProcessPoolExecutor(max_workers=opt.workers) as pool:
        from concurrent.futures import as_completed
        alljobs=[(i,c,Path(td)/f'{i}.json',opt.iters) for i,c in enumerate(cases)]
        futures=[pool.submit(worker,j) for j in alljobs]; results=[]
        for f in as_completed(futures):
            results.append(f.result());(HERE/'cpu_multistart.json').write_text(json.dumps(results))
            valid=[r for r in results if 'check' in r]
            if valid:print('checked',len(valid),'of',len(results),'minimum',min(r['check']['rotation'] for r in valid),flush=True)
