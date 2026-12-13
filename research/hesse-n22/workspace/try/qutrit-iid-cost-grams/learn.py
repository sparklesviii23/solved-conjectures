from features import *
from scipy.optimize import linprog
from scipy.linalg import qr
def shapecloud(seed,level=7):
    return np.unique(np.array(list(special(16))+list(generate(level,seed))),axis=0)
def game_init(R,v):
    _,Q=build(R)
    for i,(r,q) in enumerate(zip(R,Q)):
        o=Oracle(q,r[4],v)
        a=o.extreme(np.zeros(12))
        if a is not None:yield i,o,a
def fit(G,free,reg=1.e-6):
    n=len(G[0])
    sol=linprog(np.r_[np.zeros(free),np.full(n-free,reg),-1.],A_ub=np.c_[-G,np.ones(len(G))],b_ub=np.zeros(len(G)),bounds=[(-1.,1.)]*free+[(0.,1.)]*(n-free)+[(None,None)],method='highs-ipm',options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-10})
    assert sol.success,sol.message
    return sol.x[:-1],sol.x[-1],-sol.ineqlin.marginals
def shrink(M,n):
    _,R,p=qr(M[:,:n],pivoting=True,mode="economic")
    r=(abs(R.diagonal())>1.e-8).sum()
    return np.r_[np.sort(p[:r]),np.arange(n,M.shape[1])],int(r)
def terms(R,opts,cols=None,level=0,batch=12):
    i,j=np.triu_indices(12);a=np.arange(78)
    W=np.eye(12)[i]+np.eye(12)[j]*(i!=j)[:,None]
    for k in range(0,len(R),batch):
        S=R[k:k+batch]
        F,n=matrix(np.repeat(S,78,axis=0),np.tile(W,(len(S),1)),opts,level)
        if cols is not None:F=F[:,cols]
        F=F.reshape(len(S),78,-1)
        ix=np.where(i==j)[0]
        H=F[:,ix,:]
        p=(F-H[:,i,:]-H[:,j,:])*.5
        p[:,ix,:]=H
        yield p
def oracle(o,X,M,stop=-1.e6,steps=8):
    vals=np.einsum("ij,ti,tj->t",M,X,X)
    x=X[vals.argmin()]
    a=x@M@x
    for _ in range(steps):
        g=M@x
        if np.linalg.norm(g)<1.e-10:break
        y=o.extreme(g/np.linalg.norm(g))
        if y is None:break
        b=x@M@y-a;c=y@M@y
        if b<0 and c>a+b:
            t=-b/(c-a-2*b)
            z=t*y+(1-t)*x
        else:z=y if c<a else x
        b=z@M@z
        if b<a-2.e-10:x,a=z,b
        else:break
        if b<stop:break
    return a,x
def mat(T,z):
    i,j=np.triu_indices(12)
    G=np.zeros((len(T),12,12))
    G[:,i,j]=G[:,j,i]=T@z
    return G
def bil(T,C):
    i,j=np.triu_indices(12)
    return np.einsum("rin,ri->rn",T,C[:,i]*C[:,j]*(1+(i!=j)))
def run(tag='pilot',seed=374,loops=60,level=7,N=6,d=4,h=4,fam=0,allterms=0,lvl=0,v=.79313):
    rng=np.random.default_rng(seed)
    opts=(N,d,h,fam,allterms)
    t0=time.perf_counter()
    R=shapecloud(seed,level)
    allrows=list(game_init(R,v));idx=[i for i,o,a in allrows];R=R[idx]
    O=[o for i,o,a in allrows];c=np.array([a for i,o,a in allrows])
    print("prepared",len(R),"seconds",time.perf_counter()-t0,flush=True)
    S=np.array(list(generate(9,1243))+list(special(4)))
    F0,n=matrix(S,rng.normal(size=(len(S),12)),opts,lvl)
    cols,free=shrink(F0,n)
    T=np.concatenate(list(terms(R,opts,cols,lvl)))
    print("features",T.shape,"signed",free,"seconds",time.perf_counter()-t0,flush=True)
    G=bil(T,c)
    test,_=matrix(R,c,opts,lvl)
    assert np.max(abs(G-test[:,cols]))<1.e-8
    costs=[[x]for x in c]
    J=np.arange(len(R));C=c.copy()
    for i in range(loops):
        z,gap,mu=fit(G,free)
        act=mu>1.e-9
        print(i,"gap",gap,"active",sum(act),"rows",len(G),"nf",free,"sum",z[free:].sum(),"time",time.perf_counter()-t0,flush=True)
        np.savez(tag+".npz",rows=R,cost=C,idx=J,z=z,gap=gap,weights=mu,opts=opts,v=v,free=free,cols=cols,lvl=lvl)
        if gap<1.e-8:break
        H=mat(T,z)
        extra=[]
        for j,o in enumerate(O):
            a,x=oracle(o,np.array(costs[j]),H[j],stop=-gap)
            if a<gap*.985:
                extra.append((a,j,x))
                costs[j].append(x)
        if not extra:break
        extra.sort(key=lambda t:t[0])
        print("  below",len(extra),"worst",extra[0][0],"at",R[extra[0][1]],flush=True)
        ids=[t[1]for t in extra];X=np.stack([t[2]for t in extra])
        if len(G)>2000:
            keep=np.unique(np.r_[np.arange(len(mu))[mu>1.e-11],np.arange(max(0,len(G)-750),len(G))])
            G,J,C=G[keep],J[keep],C[keep]
        G=np.vstack((G,bil(T[ids],X)))
        J=np.r_[J,ids];C=np.vstack((C,X))
if __name__=="__main__":run(sys.argv[1],*map(int,sys.argv[2:]))
