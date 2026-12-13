from floor import *
def stress(tag,level=9,seed=992,tries=1,n=36):
    d=np.load(tag+'.npz');N,k,h,z,g,nu,delta=d['opts']
    opts=(int(N),int(k),int(h),int(z),int(g),nu,delta)
    rng=np.random.default_rng(seed)
    cloud=np.unique(np.array(list(generate(level,seed))+list(special2(n))),axis=0)
    # Omit exact duplicates of training rows, keep near duplicates.
    trained=set(map(tuple,d['rows']))
    cloud=np.array([r for r in cloud if tuple(r)not in trained])
    t0=time.perf_counter()
    X=[];rows=[];vals=[]
    for i in range(0,len(cloud),24):
        R=cloud[i:i+24]
        H=mat(np.concatenate(list(tensors(R,opts))),d['z'])
        for r,q,M in zip(R,build(R)[1],H):
            o=Floor(q,r[-1],delta)
            x=o.extreme(np.zeros(12))
            if x is None:continue
            val,x0=oracle(o,np.array([x]),M,steps=12)
            for _ in range(tries):
                y=o.extreme(rng.normal(size=12))
                if y is None:continue
                a,b=oracle(o,np.array([y]),M,steps=12)
                if a<val:val,x0=a,b
            X.append(x0);rows.append(r);vals.append(val)
    rows=np.array(rows);X=np.array(X);vals=np.array(vals)
    H=np.einsum("nik,krs->nirs",X.reshape(-1,3,4),P)
    rel=np.linalg.eigvalsh(H)[:,:,0]/tr(H)
    assert rel.min()>delta-1.e-4
    direct=packed0(rows,X,opts)[0]@d['z']
    assert np.max(abs(vals-direct))<1.e-7
    i=vals.argmin()
    print(tag,'cloud',len(cloud),'kept',len(X),'gap',d["gap"],'negative',sum(vals<-1.e-7),'min',vals.min(),'lowest delta',rel.min(),'seconds',time.perf_counter()-t0,flush=True)
    print(tag,rows[i],gram(rows[i]),X[i],flush=True)
    np.savez_compressed(tag+'-fresh.npz',cost=X,rows=rows,vals=vals,opts=opts)
if __name__=="__main__":stress(sys.argv[1],*map(int,sys.argv[2:]))
