from grad import *
from trainf import oracle
def addcuts(row,c,k=12):
    A,R=find(row[None],c[None])
    Q=build(row[None])[1]
    D=Aplanes(Q)[0]
    score,T,F,G,w,r=descend(A,R,k)
    i,j=pair.T
    g=np.where(i==j,g4,g5)
    L=np.einsum("alij,aji->al",D[i],F[0]).real+np.einsum("alij,aji->al",D[j],G[0]).real
    L-=g[:,None]*(tr(F[0])[:,None]*s[i]+tr(G[0])[:,None]*s[j])
    U=L[:,None,:]+col((w*r)[0]/cap)*s
    a=np.einsum("ijk,k->ij",U,c)
    assert np.max(abs(a.min(axis=1)-score[0]))<1.e-7
    mask=score[0]<-1.e-8
    return U[mask].reshape(-1,12),score.min()
def recut(row,old,J,v,seed,maxcuts=50,starts=4):
    rng=np.random.default_rng(seed)
    q=build(row[None])[1][0]
    Z=filters(row[None],1)[0]
    t0=time.perf_counter()
    cur=old
    history=[]
    for it in range(maxcuts):
        val=cur@J@cur
        E,bound=addcuts(row,cur)
        history.append([val,bound,len(Z)])
        if not len(E) or val>1.e-7:
            return val,cur,np.array(history)
        Z=np.vstack([Z,E])
        O=Filtered(q,Z,v)
        X=[]
        for d in [J@cur,np.zeros(12),*rng.normal(size=(starts,12))]:
            y=O.extreme(d)
            if y is not None:X.append(y)
        if not X:return np.nan,cur,np.array(history)
        best=np.inf
        for y in X:
            x,a=oracle(O,y[None],J,-.1,14)
            if a<best:cur,best=x,a
    return -np.inf,cur,np.array(history)
def run(seed,starts,out):
    d=np.load("../qutrit-adaptive-filter-triples/rows.npz")
    z=np.load("../qutrit-adaptive-filter-triples/full.npz")
    idx=np.flatnonzero(d['vals']<-1.e-8)
    R=d['rows'][idx]
    C=d['cost'][idx]
    v=float(z['v'])
    M=np.einsum('tijk,i->tjk',augment(R,z['args'])[0],z['z'])
    vals=[];A=[];H=[];t0=time.perf_counter()
    for i,(r,c,J) in enumerate(zip(R,C,M)):
        val,cur,h=recut(r,c,J,v,seed+i,35,starts)
        vals.append(val);A.append(cur);H.extend(np.c_[np.full(len(h),i),h])
        print(i,round(h[0,0],7),round(h[0,1],7),len(h),val,h[-1,1],"time",round(time.perf_counter()-t0,2),flush=True)
    np.savez(out+'.npz',vals=vals,rows=R,cost=A,history=H)
    print("positive",sum(a>1.e-7 for a in vals),"negative",sum(np.isfinite(a)and a<0 for a in vals),"skipped",sum(not np.isfinite(a)for a in vals))
if __name__=="__main__":run(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
