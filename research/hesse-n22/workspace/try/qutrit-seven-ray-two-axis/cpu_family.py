"""Refine the worst local minima and probe four-ray-supported thin clusters."""
from cpu_multistart import *

def realizable(r,w):
    r/=np.linalg.norm(r,axis=1,keepdims=True)
    S=np.einsum('i,ij,ik->jk',w,r,r.conj())
    ev,u=np.linalg.eigh(S);a=(u*np.sqrt(np.maximum(ev,ev[-1]/(2-1e-10))/ev))@u.conj().T
    r=r@a.T;n=np.linalg.norm(r,axis=1);r/=n[:,None];w=w*(n*n);w/=w.sum()
    return r,w

def family():
    rng=np.random.default_rng(726802)
    # Start from deterministic earlier descents on these original seeds.
    old=json.loads((HERE/'cpu_multistart.json').read_text())
    selected=['whiten-4-10-perturb','whiten-4-20-perturb','gplus-0']
    cases=[]
    for src in selected:
        got=next((v for v in old if v['start']==src),None)
        if got is None:continue
        c=got['geometry'];r=unpack(c['r']);w=np.array(c['weights'])
        for e in [0,.001,.02,.08]:
            z=r+e*(rng.normal(size=r.shape)+1j*rng.normal(size=r.shape)); z,v=realizable(z,w)
            cases.append(dict(name=f'{src}-restart-{e}',r=[z.real.tolist(),z.imag.tolist()],weights=v.tolist()))
    # 4 core rays delineate a Parseval 4x3 isometry before a condition-two stretch.
    for n in range(13):
        A=rng.normal(size=(4,3))+1j*rng.normal(size=(4,3))
        V=np.linalg.qr(A)[0];W=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
        ev=np.array([1., [1.,1.2,1.8,2.][n%4],2.])
        rc=V @ (W*np.sqrt(ev)) @ W.conj().T
        w=(np.linalg.norm(rc,axis=1)**2);w/=w.sum();rc/=np.linalg.norm(rc,axis=1,keepdims=True)
        copy_idx=rng.choice(4,3,replace=n%3==0)
        rc=np.r_[rc,rc[copy_idx]+10**rng.uniform(-4,-.8)*(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))]
        z,v=realizable(rc,np.r_[w,[0]*3]);cases.append(dict(name=f'four-core-{n}',r=[z.real.tolist(),z.imag.tolist()],weights=v.tolist()))
    return cases

if __name__=='__main__':
    from concurrent.futures import as_completed
    data=family()
    with TemporaryDirectory() as td,ProcessPoolExecutor(max_workers=3) as pool:
        futures=[pool.submit(worker,(i,c,Path(td)/f'{i}.json',320)) for i,c in enumerate(data)];results=[]
        for f in as_completed(futures):
            results.append(f.result());(HERE/'cpu_family.json').write_text(json.dumps(results))
            valid=[r for r in results if 'check' in r]
            print(len(results), min((r['check']['rotation'],r['start']) for r in valid) if valid else 'none',flush=True)
