from ordered import *
def rowscore(rows,cost,args,step=128):
    out=[]
    for i in range(0,len(rows),step):
        H=augment(rows[i:i+step],args)[0]
        out.append(np.einsum("tij,tj->ti",H,cost[i:i+step]))
    return np.vstack(out)
def cuts(R,z,v,args,bsize=192):
    seen=0;ok=0;out=[]
    for j in range(0,len(R),bsize):
        rows=R[j:j+bsize]
        X,free=augment(rows,args)
        _,Q=build(rows)
        A=np.einsum('i,tij->tj',z,X)
        for i in range(len(rows)):
            O=Prices(Q[i],rows[i,8:11],v)
            val=O.extreme(A[i])
            seen+=1
            if val is None:continue
            ok+=1
            g=A[i]@val
            out.append((g,rows[i],val))
    out.sort(key=lambda t:t[0])
    return out,seen
def refit(src,dst,n,wt,hn,batch,loops,seed,reg=1.e-6):
    t=time.perf_counter()
    d=np.load(src+'.npz');args=np.array([6,n,hn,1,wt]);v=float(d['v'])
    R=d['rows'][d['idx']];A=d['cost']
    if R.shape[1]==8:R=appendRank(R,A)
    free=augment(R[:1],args)[1]
    G=rowscore(R,A,args)
    for it in range(loops):
        z,gap,mu=fit(G,free,reg=reg)
        act=mu>1.e-9
        print(it,"gap",gap,"active",sum(act),"rows",len(G),"nf",free,"sum",z[free:].sum(),"time",time.perf_counter()-t,flush=True)
        np.savez(dst+'.npz',rows=R,cost=A,idx=np.arange(len(A)),z=z,gap=gap,weights=mu,args=args,v=v,free=free)
        if gap<1.e-7:break
        sample=dataset(batch,seed+it,wt,"physical")
        rng=np.random.default_rng(seed+it)
        prev=np.unique(R[act],axis=0)
        if it%6==0:
            s=np.unique(R,axis=0)
            if len(s)>750:s=s[rng.choice(len(s),750,replace=False)]
            prev=np.vstack([prev,s])
        sample=np.vstack([sample,prev[:160,:8]])
        fresh=np.column_stack([sample,perms[rng.integers(6,size=len(sample))]])
        L,_=cuts(np.vstack([prev,fresh]),z,v,args)
        bad=[r for r in L if r[0]<gap*.995]
        print("  fresh+active",len(L),"miss",sum(r[0]<0 for r in L),"new",len(bad),"min",L[0][0],"at",L[0][1].round(5),flush=True)
        if not bad:continue
        vals,b,c=zip(*bad)
        b=np.array(b);c=np.array(c)
        use=np.arange(len(R))
        if len(use)>2800:
            use=np.unique(np.r_[use[act],use[-1600:],np.argsort(G@z)[:650]])
        G=np.vstack([G[use],rowscore(b,c,args)])
        R=np.vstack([R[use],b]);A=np.vstack([A[use],c])
if __name__=="__main__":refit(*sys.argv[1:3],*map(int,sys.argv[3:9]),*map(float,sys.argv[9:]))
