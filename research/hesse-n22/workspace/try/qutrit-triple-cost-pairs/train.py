from paired import *
def rowscore(R,C,args,step=64):
    out=[]
    for j in range(0,len(R),step):
        H=augment(R[j:j+step],args)[0]
        c=C[j:j+step]
        out.append(np.einsum("tijk,tj,tk->ti",H,c,c,optimize=True))
    return np.vstack(out)
def step(x,y,M):
    a=x@M@x
    b=x@M@y-a
    c=y@M@y
    if b<0 and c>a+b:
        t=-b/(c-a-2*b)
        return t*y+(1-t)*x
    return y if c<a else x
def oracle(O,X,M,stop,steps):
    vals=np.einsum("ij,ti,tj->t",M,X,X)
    x=X[vals.argmin()]
    a=x@M@x
    for it in range(steps):
        g=M@x
        t=np.linalg.norm(g)
        if t<1.e-10:break
        y=O.extreme(g/t)
        if y is None:break
        z=step(x,y,M)
        b=z@M@z
        if b<a-2.e-10:x,a=z,b
        else:break
        if b<stop:break
    return x,a
def cuts(R,Z,v,args,known,stop,steps,starts=0,seed=0,bsize=64):
    out=[];rng=np.random.default_rng(seed)
    for j in range(0,len(R),bsize):
        rows=R[j:j+bsize]
        X,free=augment(rows,args)
        _,Q=build(rows)
        A=np.einsum('i,tijk->tjk',Z,X)
        for i,row in enumerate(rows):
            O=Oracle(Q[i],0,v)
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
    X,free=augment(R[:1],args)
    G=rowscore(R,A,args)
    for it in range(loops):
        z,gap,mu=fit(G,free,reg=reg)
        act=mu>1.e-9
        print(it,"gap",gap,"active",sum(act),"rows",len(G),"nf",free,"sum",z[free:].sum(),"time",time.perf_counter()-t0,flush=True)
        np.savez(dst+'.npz',rows=R,cost=A,idx=np.arange(len(A)),z=z,gap=gap,weights=mu,args=args,v=v,free=free)
        if gap<1.e-8:break
        sample=dataset(batch,seed+it,3,"physical")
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
