from residual import *
def rowscore(rows,cost,args,step=128):
    out=[]
    for i in range(0,len(rows),step):
        H=augment(rows[i:i+step],args)[0]
        out.append(np.einsum("tij,tj->ti",H,cost[i:i+step]))
    return np.vstack(out)
def cuts(R,z,v,args,bsize=128):
    out=[]
    for j in range(0,len(R),bsize):
        rows=R[j:j+bsize]
        X,free=augment(rows,args)
        A=np.einsum('i,tij->tj',z,X)
        for i,row in enumerate(zip(*geo(rows))):
            O=Costs(*row,v)
            val=O.extreme(A[i])
            if val is None:continue
            g=A[i]@val
            out.append((g,rows[i],val))
    out.sort(key=lambda t:t[0])
    return out
def refit(src,dst,n,wt,hn,order,f,extra,batch,loops,seed,reg=1.e-6):
    t0=time.perf_counter()
    d=np.load(src+'.npz');args=np.array([n,wt,hn,order,f,extra]);v=float(d['v'])
    R=d['rows'][d['idx'],:8];A=d['cost']
    X,free=augment(R[:1],args)
    if A.shape[1]!=22:
        keep=d['weights']>1.e-9
        R=np.unique(R[keep],axis=0)
        sam=dataset(batch,seed+100,3,'physical')
        y=cuts(np.vstack([R,sam]),np.zeros(X.shape[1]),v,args)
        R=np.array([r for _,r,c in y])
        A=np.array([c for _,r,c in y])
    G=rowscore(R,A,args)
    for it in range(loops):
        z,gap,mu=fit(G,free,reg=reg)
        act=mu>1.e-9
        print(it,"gap",gap,"active",sum(act),"rows",len(G),"nf",free,"sum",z[free:].sum(),"time",time.perf_counter()-t0,flush=True)
        np.savez(dst+'.npz',rows=R,cost=A,idx=np.arange(len(A)),z=z,gap=gap,weights=mu,args=args,v=v,free=free)
        if gap<1.e-7:break
        sample=dataset(batch,seed+it,3,"physical")
        rng=np.random.default_rng(seed+it)
        prev=np.unique(R[act],axis=0)
        if it%6==0:
            rest=np.unique(R,axis=0)
            if len(rest)>600:rest=rest[rng.choice(len(rest),600,replace=False)]
            prev=np.vstack([prev,rest])
        L=cuts(np.vstack([prev,sample]),z,v,args)
        bad=[r for r in L if r[0]<gap*.995]
        print("  fresh+active",len(L),"miss",sum(r[0]<0 for r in L),"new",len(bad),"min",L[0][0],"at",L[0][1].round(5),flush=True)
        if not bad:continue
        vals,b,c=zip(*bad[:500])
        b=np.array(b);c=np.array(c)
        use=np.arange(len(R))
        if len(use)>2300:
            use=np.unique(np.r_[use[act],use[-1000:],np.argsort(G@z)[:650]])
        G=np.vstack([G[use],rowscore(b,c,args)])
        R=np.vstack([R[use],b]);A=np.vstack([A[use],c])
if __name__=="__main__":refit(*sys.argv[1:3],*map(int,sys.argv[3:12]),*map(float,sys.argv[12:]))
