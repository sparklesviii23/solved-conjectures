from tight import *
def last():
    i=7
    d=np.load('tight.npz')
    z=np.load("../qutrit-adaptive-filter-triples/full.npz")
    r=d['rows'][i];cur=d['cost'][i]
    F=d['filters'];Z=F[F[:,0]==i,1:]
    J=np.einsum("ijk,i->jk",augment(r[None],z['args'])[0][0],z['z'])
    q=build(r[None])[1][0]
    v=float(z['v']);rng=np.random.default_rng(4331);t0=time.perf_counter()
    for it in range(151):
        val=cur@J@cur
        E,bound=addcuts(r,cur,22)
        if not len(E)and val<1.e-7:E,bound=onecut(r,cur,[],it)
        print(it,val,bound,len(Z),"seconds",time.perf_counter()-t0,flush=True)
        np.savez("last.npz",z=Z,r=r,c=cur,val=val,bound=bound)
        if not len(E) or val>1.e-7:break
        Z=np.vstack([Z,E])
        O=Filtered(q,Z,v)
        X=[]
        for a in [J@cur,np.zeros(12),*rng.normal(size=(2,12))]:
            y=O.extreme(a)
            if y is not None:X.append(y)
        if not X:
            print("skipped")
            break
        best=np.inf
        for y in X:
            x,a=oracle(O,y[None],J,-.1,10)
            if a<best:cur,best=x,a
if __name__=="__main__":last()
