from fresh import *
def rowscore(rows,cost,args,step=180):
    out=[]
    for i in range(0,len(rows),step):
        H=features(rows[i:i+step],*args)[0]
        out.append(np.einsum("tij,tj->ti",H,cost[i:i+step]))
    return np.vstack(out)
def adaptive(src,attack,dst,batch,loops,seed,mode,reg):
    t=time.perf_counter()
    d=np.load(src+'.npz');args=d['args'];v=float(d['v']);free=int(d['free'])
    act=d['weights']>1.e-10
    R=d['rows'][d['idx']];A=d['cost']
    a=np.load(attack+'.npz')
    use=a['vals']<max(.005,float(d['gap']))
    R=np.vstack([R,a['rows'][use]]);A=np.vstack([A,a['cost'][use]])
    G=rowscore(R,A,args)
    for it in range(loops):
        z,gap,mu=fit(G,free,reg=reg)
        act=mu>1.e-9
        print(it,"gap",gap,"active",sum(act),"rows",len(G),"sum",z[free:].sum(),"time",time.perf_counter()-t,flush=True)
        np.savez(dst+'.npz',rows=R,cost=A,idx=np.arange(len(A)),z=z,gap=gap,weights=mu,args=args,v=v,free=free)
        if gap<1.e-7:break
        sample=dataset(batch,seed+it,args[-1],mode)
        prev=np.unique(R[act],axis=0)
        if it%6==0:
            s=np.unique(R,axis=0)
            if len(s)>750:s=s[np.random.default_rng(seed+it).choice(len(s),750,replace=False)]
            prev=np.vstack([prev,s])
        L,_=cuts(np.vstack([prev,sample]),z,v,args)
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
if __name__=="__main__":adaptive(*sys.argv[1:4],*map(int,sys.argv[4:7]),sys.argv[7],float(sys.argv[8]))
