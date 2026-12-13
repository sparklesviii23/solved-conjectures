from restrictions import *
from train import rowscore,oracle
def cuts(R,Z,v,args,known,stop,steps,starts=0,seed=0,bsize=64):
    R=R[eligibility(R)]
    out=[];rng=np.random.default_rng(seed)
    for j in range(0,len(R),bsize):
        rows=R[j:j+bsize]
        X,free=augment(rows,args)
        _,Q=build(rows)
        F=filters(rows,1)
        A=np.einsum('i,tijk->tjk',Z,X)
        for i,row in enumerate(rows):
            O=Filtered(Q[i],F[i],v)
            init=known.get(tuple(row),[])
            if not init:
                y=O.extreme(np.zeros(12))
                if y is None:continue
                init=[y]
            x,a=oracle(O,np.array(init),A[i],stop,steps)
            for k in range(starts):
                if a<stop:break
                y=O.extreme(rng.normal(size=12))
                if y is None:continue
                y,b=oracle(O,y[None],A[i],stop,steps)
                if b<a:x,a=y,b
            out.append((a,row,x))
    out.sort(key=lambda t:t[0])
    return out
def refit(src,dst,n,wt,hn,k,g,full,batch,loops,seed,reg=1.e-6):
    t0=time.perf_counter()
    d=np.load(src+'.npz');args=np.array([n,wt,hn,k,g,full]);v=float(d['v'])
    R=d['rows'][d['idx'],:8];A=d['cost'][:,:12]
    U=eligibility(R)
    R=R[U];A=A[U]
    J=np.einsum("tij,tj->ti",filters(R,1),A).min(axis=1)>=-1.e-8
    R=R[J];A=A[J]
    if src.endswith("richer"):
        U=np.load("../qutrit-triple-cost-pairs/freshq.npz");B=U["rows"];P=U["cost"]
        U0=eligibility(B);B=B[U0];P=P[U0]
        J=np.einsum("tij,tj->ti",filters(B,1),P).min(axis=1)>=-1.e-8
        R=np.vstack([R,B[J]]);A=np.vstack([A,P[J]])
    X,free=augment(R[:1],args)
    G=rowscore(R,A,args)
    for it in range(loops):
        z,gap,mu=fit(G,free,reg=reg)
        act=mu>1.e-9
        print(it,"gap",gap,"active",sum(act),"rows",len(G),"nf",free,"sum",z[free:].sum(),"time",time.perf_counter()-t0,flush=True)
        np.savez(dst+'.npz',rows=R,cost=A,idx=np.arange(len(A)),z=z,gap=gap,weights=mu,args=args,v=v,free=free)
        if gap<1.e-8:break
        sample=dataset(batch,seed+it,3,"physical")
        # Include edge families with an orthogonal or nearly orthogonal first ray.
        edge=sample[:96].copy()
        edge[:,:2]*=0. if it%2 else .01
        V=build(edge)[0];W=edge[:,5:8]
        lim=np.linalg.eigvalsh((col(W)*outer(V,V)).sum(axis=1))[:,-1]
        W/=np.maximum(1.,lim[:,None])
        sample=np.vstack([sample,edge])
        rng=np.random.default_rng(seed+it)
        prev=np.unique(R[act],axis=0)
        if it%6==0:
            rest=np.unique(R,axis=0)
            if len(rest)>320:rest=rest[rng.choice(len(rest),320,replace=False)]
            prev=np.vstack([prev,rest])
        known={}
        for r,c in zip(R,A):known.setdefault(tuple(r),[]).append(c)
        L=cuts(np.vstack([prev,sample]),z,v,args,known,-gap*2,5,0,seed+it)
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
