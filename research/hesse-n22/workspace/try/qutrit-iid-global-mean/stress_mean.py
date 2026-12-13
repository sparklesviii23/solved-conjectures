from refine_mean import *
from concurrent.futures import ProcessPoolExecutor
def buildM(T):
    R,z,opts=T
    return mat(np.concatenate(list(tg(R,opts))),z)
def worst(O,H,seeds,rng,count):
    X=list(seeds)
    if not X:
        a=O.extreme(np.zeros(13))
        if a is None:return
        X.append(a)
    a,x=oracle(O,np.array(X),H,steps=12)
    for k in range(count):
        u=O.extreme(rng.normal(size=13))
        if u is None:continue
        X.append(u)
    if count:
        b,y=oracle(O,np.array(X),H,steps=12)
        if b<a:a,x=b,y
    return a,x
def score(T):
    R,z,opts,v,count,seed=T
    rng=np.random.default_rng(seed)
    H=buildM((R,z,opts));Q=build(R)[1]
    out=[]
    for r,M,B in zip(R,H,Q):
        O=MeanOracle(B,r[4],v)
        ax=worst(O,M,[],rng,count)
        if ax is not None:out.append((ax[0],r,ax[1]))
    return out
def special2(n):
    for x in np.linspace(0,1,n):
        for r in [-1,0,1]:
            yield x,x,r,0.,0.
        yield x,x,1.,0.,1.
        yield x,0.,0.,0.,0.
    # Perpendicular two-plane doublets, arbitrary phase and collision sectors.
    for x in np.linspace(0,.5,n//3):
        for z in np.linspace(0,1,n//3):
            yield x,x,2*z-1,0.,0.
            yield x,x,2*z-1,2*(z*(1-z))**.5,0.
            yield x,x,2*z-1,1.8*(z*(1-z))**.5,0.
            yield x,z,-1.,0.,0.
def run(src,dst,level=9,seed=992,count=1,n=36,workers=3):
    t0=time.perf_counter()
    d=np.load(src+'.npz');z=d['z'];opts=tuple(d['opts']);v=float(d['v'])
    cloud=list(special2(n))+list(generate(level,seed))
    cloud=np.unique(np.array(cloud),axis=0)
    out=[]
    tasks=[(cloud[j:j+14],z,opts,v,count,seed+j)for j in range(0,len(cloud),14)]
    with ProcessPoolExecutor(workers)as ex:
        for i,S in enumerate(ex.map(score,tasks),1):
            out+=S
            if i%20==0:print("batch",i,"kept",len(out),"time",time.perf_counter()-t0,flush=True)
    out.sort(key=lambda t:t[0])
    R=np.array([r for a,r,x in out]);C=np.array([x for a,r,x in out]);vals=np.array([a for a,r,x in out])
    print("trials",len(cloud),"evaluated",len(R),"negative",sum(vals<-1.e-7),"worst",vals.min(),"time",time.perf_counter()-t0)
    for a,r,c in out[:8]:print(round(a,7),r,np.round(c,4))
    np.savez(dst+".npz",rows=R,cost=C,idx=np.arange(len(R)),vals=vals,z=z,opts=opts,v=v,free=d['free'])
if __name__=="__main__":run(sys.argv[1],sys.argv[2],*map(int,sys.argv[3:]))
