from average import *
from learn import oracle
def mat(T,z):
    i,j=np.triu_indices(13)
    G=np.zeros((len(T),13,13))
    G[:,i,j]=G[:,j,i]=T@z
    return G
def bil(T,C):
    i,j=np.triu_indices(13)
    return np.einsum("rin,ri->rn",T,C[:,i]*C[:,j]*(1+(i!=j)))
def tg(R,opts,batch=10):
    i,j=np.triu_indices(13)
    W=np.eye(13)[i]+np.eye(13)[j]*(i!=j)[:,None]
    for k in range(0,len(R),batch):
        S=R[k:k+batch]
        F,n,dims=packed(np.repeat(S,91,axis=0),np.tile(W,(len(S),1)),opts)
        F=F.reshape(len(S),91,-1)
        ix=np.where(i==j)[0]
        H=F[:,ix,:]
        p=(F-H[:,i,:]-H[:,j,:])*.5
        p[:,ix,:]=H
        yield p
def direct(z,cols,nfree,n,directions):
    w=np.zeros(n)
    w[cols]=z[:len(cols)]
    for (i,u),a in zip(directions,z[len(cols):]):
        if abs(a)>1.e-13:w[nfree+i:nfree+i+len(u)]+=u*a
    return w
def refine(src,dst,loops=60,N=6,d=4,h=4,fam=0,allterms=0,fresh=0,seed=14346):
    t0=time.perf_counter()
    a=np.load(src+'.npz');R=a['rows'];C=a['cost'];J=a['idx'];v=float(a['v'])
    rng=np.random.default_rng(seed)
    opts=(N,d,h,fam,allterms)
    if C.shape[1]==12:
        C=np.c_[C,np.full(len(C),1/3)]
    if fresh:
        add=np.array(list(generate(fresh,seed)))
        h0=list(game_init(add,v))
        C=np.vstack([C,[np.r_[x,1/3]for i,o,x in h0]])
        J=np.r_[J,np.arange(len(h0))+len(R)]
        R=np.vstack([R,[add[i]for i,o,x in h0]])
    O=[MeanOracle(q,r[4],v,N)for q,r in zip(build(R)[1],R)]
    # Select a feasible mean scale by the two-price bounds, otherwise
    # replace the starting row by a feasible local cost.
    T0=[];idx0=[]
    for i,op in enumerate(O):
        select=J==i
        cold=op.extreme(np.zeros(13))
        if cold is None:continue
        X=C[select]
        if len(X):
            s=X[:,:12].reshape(-1,3,4)[:,:,:2].sum(-1)
            use=np.maximum(0,s.min(axis=1)/.23)
            good=(use>=.16)&(s.max(axis=1)<=1.2)
            X=X[good].copy()
            X[:,12]=np.minimum(X[:,12],use[good])
            T0.extend(X)
            idx0.extend([i]*len(X))
        T0.append(cold);idx0.append(i)
    C=np.stack(T0);J=np.array(idx0)
    T=np.concatenate(list(tg(R,opts)))
    G,nf,dims=packed(R[J],C,opts)
    assert np.max(abs(G-bil(T[J],C)))<1.e-7
    cloud=np.array(list(generate(9,1243))+list(special(6)))
    G0,n,_=packed(cloud,rng.normal(size=(len(cloud),13)),opts)
    c,free=shrink(G0,n)
    cols=c[:free]
    print('size',G.shape,'shapes',len(R),'nf',nf,'rank',free,'seconds',time.perf_counter()-t0,flush=True)
    directions=standard(dims,mode=0)
    if "dn"in a.files and a["cost"].shape[1]==13 and tuple(a["opts"])==opts:
        directions=[(j,k[:n])for j,k,n in zip(a["di"],a["dv"],a["dn"])]
    hist=[[]for _ in range(len(R))]
    for j,x in zip(J,C):hist[j].append(x)
    for it in range(loops):
        if it%10==0 and it:
            # Price well-rounded basis vectors and recently active directions.
            orig=standard(dims,mode=0)
            directions=orig+[u for j,u in enumerate(directions)if j>=len(orig)and (j>=len(directions)-80 or j>=len(z)-free or z[free+j]>1.e-10)]
        W=G[:,nf:]
        F=np.c_[G[:,cols],conv(W,directions)]
        for inner in range(6):
            z,gap,mu=fit(F,free,reg=1.e-8)
            bad=sorted(cuts(mu@W,dims,1.e-7),key=lambda a:-a[0])
            total=sum(x for x,_,_ in bad)
            if not bad or inner==5 or inner and gap>3.e-6:break
            extra=[(i,x)for y,i,x in bad]
            directions+=extra
            F=np.c_[F,conv(W,extra)]
        w=direct(z,cols,nf,G.shape[1],directions)
        assert np.max(abs(F@z-G@w))<1.e-7
        active=mu>1.e-9
        print(it,'round',inner,'gap',round(gap,11),'active',sum(active),'n',len(G),'mass',round(z[free:].sum(),6),'eig',len(bad),round(total,8),'dir',len(directions),'seconds',round(time.perf_counter()-t0,1),flush=True)
        M=max(len(x)for i,x in directions)
        np.savez(dst+'.npz',rows=R,cost=C,idx=J,z=w,gap=gap,weights=mu,opts=opts,v=v,free=nf,di=[i for i,x in directions],dn=[len(x)for i,x in directions],dv=[np.pad(x,(0,M-len(x)))for i,x in directions])
        if gap<1.e-8 and not bad:break
        if gap<1.e-8:
            directions+=[(i,x)for y,i,x in bad]
            continue
        scores=mat(T,w)
        idx=np.arange(len(R))if it%5==0 else np.unique(np.r_[J[active],rng.choice(len(R),min(60,len(R)),replace=False)])
        more=[]
        for i in idx:
            X=hist[i]
            if not X:
                x=O[i].extreme(np.zeros(13))
                if x is None:continue
                X.append(x)
            val,x=oracle(O[i],np.array(X),scores[i],stop=-gap,steps=6)
            if val<.98*gap:
                X.append(x)
                more.append((val,i,x))
        directions+=[(i,x)for y,i,x in bad]
        if not more:
            if it%5==0:break
            continue
        more.sort(key=lambda t:t[0])
        print('  below',len(more),'worst',round(float(more[0][0]),8),'at',R[more[0][1]],flush=True)
        ids=[t[1]for t in more];X=np.stack([t[2]for t in more])
        if len(G)>1300:
            keep=np.unique(np.r_[np.arange(len(mu))[mu>1.e-11],np.arange(max(0,len(G)-600),len(G))])
            G,J,C=G[keep],J[keep],C[keep]
        G=np.vstack((G,bil(T[ids],X)))
        J=np.r_[J,ids];C=np.vstack((C,X))
if __name__=="__main__":refine(sys.argv[1],sys.argv[2],*map(int,sys.argv[3:]))
