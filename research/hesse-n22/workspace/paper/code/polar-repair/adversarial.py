"""Local complex Stiefel search minimizing a support upper bound, then testing every default."""
from dual_search import *
raw=json.loads((p/'dual_stress.json').read_text());rec={}
for d in [3,4]:
    val,key=min((v,k) for k,v in raw.items() if k.startswith(str(d)))
    _,n,seed=map(int,key.split('-'));f=frame('random',d,n,seed)
    rng=np.random.default_rng(9901+d);x=None
    # Use a fixed score tolerance across proposals.
    stages=[(.012/n,30),(.002/n,60)]
    (best,*_),x=fit(f,prep(f),stages=stages)
    for j in range(42):
        step=(.17,.08,.035,.015)[j%4]
        z=f+step*(rng.normal(size=f.shape)+1j*rng.normal(size=f.shape))/np.sqrt(n)
        g=np.linalg.qr(z)[0]
        # Canonicalize the output gauge to the old frame for warm-starts.
        u,_,w=np.linalg.svd(g.conj().T@f);g=g@u@w
        (y,*_),w=fit(g,prep(g),stages=stages,initial=x)
        if y<best:best,f,x=y,g,w
    print(d,n,best,flush=True)
    rec[str(d)]=dict(upper=best,frame=np.stack([f.real,f.imag],axis=-1).tolist())
    (p/'adversaries.json').write_text(json.dumps(rec))
