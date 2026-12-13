from trainf import *
def robust(name,dst,seed,batch,steps,starts):
    d=np.load(name+'.npz');args=d['args'];v=float(d['v'])
    R=dataset(batch,seed,3,'physical')
    edge=R[:256].copy()
    edge[:,:2]*=np.random.default_rng(seed).choice([0.,.01,.1],size=(len(edge),1))
    V=build(edge)[0];W=edge[:,5:8]
    lim=np.linalg.eigvalsh((col(W)*outer(V,V)).sum(axis=1))[:,-1]
    W/=np.maximum(1.,lim[:,None])
    R=np.vstack([R,edge])
    t0=time.perf_counter();T=[]
    for j in range(0,len(R),128):
        T.extend(cuts(R[j:j+128],d['z'],v,args,{},-.1,steps,starts,seed+j))
        if j%512==0 and T:print("kept",len(T),"miss",sum(r[0]<-1.e-8 for r in T),"min",min(r[0]for r in T),"time",time.perf_counter()-t0,flush=True)
    T.sort(key=lambda t:t[0])
    print("sampled",len(R),"eligible",sum(eligibility(R)),"kept",len(T),"miss",sum(r[0]<-1.e-8 for r in T),"min",T[0][0],"time",time.perf_counter()-t0)
    for g,r,a in T[:5]:print(g,r.round(7),a.round(7))
    vals,b,c=zip(*T)
    np.savez(dst+'.npz',vals=vals,rows=b,cost=c)
if __name__=="__main__":robust(*sys.argv[1:3],*map(int,sys.argv[3:7]))
