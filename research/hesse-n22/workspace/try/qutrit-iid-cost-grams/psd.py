from learn import *
def vector(Z):
    return [A[:,*np.triu_indices(A.shape[1])]for A in Z]
def packed(R,C,opts,k=256):
    chunks=[]
    for i in range(0,len(R),k):
        F,Z=raw(R[i:i+k],C[i:i+k],opts)
        chunks.append(np.concatenate([F]+vector(Z),axis=1))
    return np.vstack(chunks),F.shape[1],[A.shape[1] for A in Z]
def vcoeff(d,v):
    i,j=np.triu_indices(d)
    return v[i]*v[j]*(1+(i!=j))
def unpack(z,d):
    A=np.empty((d,d))
    i,j=np.triu_indices(d)
    A[i,j]=A[j,i]=z
    return A
def cuts(mu,dims,eps=1.e-7):
    n=0
    for d in dims:
        t=d*(d+1)//2
        w,u=np.linalg.eigh(unpack(mu[n:n+t],d))
        for j in np.flatnonzero(w>eps)[::-1]:
            yield w[j],n,vcoeff(d,u[:,j])
        n+=t
def standard(dims,mode=1):
    out=[]
    n=0
    for d in dims:
        for i in range(d):
            out.append((n,vcoeff(d,np.eye(d)[i])))
            if not mode:continue
            for j in range(i):
                for s in [1,-1]:out.append((n,vcoeff(d,(np.eye(d)[i]+s*np.eye(d)[j])*.5**.5)))
        n+=d*(d+1)//2
    return out
def conv(M,directions):
    return np.column_stack([M[:,i:i+len(a)]@a for i,a in directions])
def act(z,signed,cols,n,directions):
    val=np.zeros(n)
    val[cols]=z[:signed]
    for (i,u),w in zip(directions,z[signed:]):val[nfree+i:nfree+i+len(u)]+=w*u
    return val
def solve(z,free,cols,directions,gap,mu,T,dims,eps=2.e-7):
    bad=sorted(cuts(mu@T[:,nfree:],dims,eps),key=lambda a:-a[0])
    c=sum(q[0]for q in bad)
    return [(i,x)for y,i,x in bad],c
def train(src,dst,rounds=30,N=6,d=4,h=4,fam=0,allterms=0,reg=1.e-7):
    global nfree
    t0=time.perf_counter()
    a=np.load(src+'.npz');R=a['rows'];C=a['cost'];J=a['idx'];v=float(a['v'])
    S=R[J]
    opts=(N,d,h,fam,allterms)
    T,nfree,dims=packed(S,C,opts)
    rng=np.random.default_rng(1347)
    cloud=np.array(list(generate(9,1243))+list(special(6)))
    G0,n,_=packed(cloud,rng.normal(size=(len(cloud),12)),opts)
    c,free=shrink(G0,n)
    cols=c[:free]
    print('size',T.shape,nfree,free,dims,flush=True)
    directions=standard(dims)
    F=np.c_[T[:,cols],conv(T[:,nfree:],directions)]
    for k in range(rounds):
        z,gap,mu=fit(F,free,reg=reg)
        vals=act(z,free,cols,T.shape[1],directions)
        assert np.max(abs(F@z-T@vals))<1.e-7
        extra,c=solve(z,free,cols,directions,gap,mu,T,dims,1.e-7)
        print(k,'gap',round(gap,10),'active',sum(mu>1.e-9),'signed',abs(mu@T[:,:nfree]).max(),'mass',z[free:].sum(),'eig',len(extra),c,'time',round(time.perf_counter()-t0,2),flush=True)
        np.savez(dst+'.npz',rows=R,cost=C,idx=J,z=vals,gap=gap,weights=mu,opts=opts,v=v,free=nfree)
        if not extra or gap>2.e-4:break
        directions+=extra
        F=np.c_[F,conv(T[:,nfree:],extra)]
if __name__=="__main__":train(sys.argv[1],sys.argv[2],*map(int,sys.argv[3:]))
