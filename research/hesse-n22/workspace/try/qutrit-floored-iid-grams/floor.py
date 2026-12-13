"""Spectral floor and design-defect tests for iid triples. Floating diagnostic."""
from refine import *
from stress import special2
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
V=.79313
class Floor:
    def __init__(self,Q,eq,d):
        M,b,cones=program(Q,eq,V)
        B=M.tolil()
        # One normalization plus either zero, four or eight equality rows.
        l=1+int(eq)*4
        for i in range(3):B[l+4*i]*=1-2*d
        self.s=cl.DefaultSolver(sp.csc_matrix((22,22)),D[0],B.tocsc(),b,cones,settings())
    def extreme(self,y):
        self.s.update(q=np.r_[y,np.zeros(10)])
        t=self.s.solve()
        if 'Solved' not in str(t.status)or max(t.r_dual,t.r_prim)>1.e-5:return None
        return np.array(t.x[:12])
def packed0(R,C,opts):
    n,d,h,f,a,nu,delta=opts
    pi,A,J=expand(R,C)
    F,Z=covariants(pi,A,J,n,d,h,f,a)
    s=tr(A)
    m2=ct(A,A)
    B2=2*m2-s*s
    L2=(1-2*delta)**2*s*s-B2
    x=ct(shift(pi),shift(pi,-1))
    iv=1/6+nu-x*x
    val=[s*s,B2,L2]
    # The opposite pair is independent of the marked slot.
    for q in val:
        for t in (iv,1/n-J):
            Z.append(((q*t).mean(1))[:,None,None])
    if n==6:
        # Six positions, outside the central window. This uses p^2>.168.
        for q in val:Z.append(((q*(.168-J)).mean(1))[:,None,None])
    return np.concatenate([F]+vector(Z),axis=1),F.shape[1],[A.shape[1] for A in Z]
def tensors(R,opts,b=6):
    i,j=np.triu_indices(12);a=np.arange(78)
    W=np.eye(12)[i]+np.eye(12)[j]*(i!=j)[:,None]
    for k in range(0,len(R),b):
        S=R[k:k+b]
        F,n,dims=packed0(np.repeat(S,78,axis=0),np.tile(W,(len(S),1)),opts)
        F=F.reshape(len(S),78,-1)
        ix=np.where(i==j)[0]
        H=F[:,ix,:]
        p=(F-H[:,i,:]-H[:,j,:])*.5
        p[:,ix,:]=H
        yield p
def lp(G,nfree,reg=1.e-7):
    n=G.shape[1]
    # max gap subject to one inequality per price row, normalized direction by direction
    q=np.r_[np.zeros(nfree),np.full(n-nfree,reg),-1.]
    C=sp.vstack([sp.csc_matrix(np.c_[-G,np.ones(len(G))]),sp.eye(n+1,format='csc')[:n],-sp.eye(n+1,format='csc')[:n]],format='csc')
    d=np.r_[np.zeros(len(G)),np.ones(n),np.ones(nfree),np.zeros(n-nfree)]
    cfg=settings();cfg.max_iter=100
    cfg.tol_feas=cfg.tol_gap_abs=cfg.tol_gap_rel=1.e-8
    sol=cl.DefaultSolver(sp.csc_matrix((n+1,n+1)),q,C,d,[cl.NonnegativeConeT(len(d))],cfg).solve()
    if 'Solved' not in str(sol.status)and max(sol.r_dual,sol.r_prim)>1.e-5:raise ArithmeticError(str(sol.status))
    x=np.array(sol.x)
    return x[:-1],x[-1],np.asarray(sol.z[:len(G)])
def compute(tag,delta,n=6,nu=0.,iters=32,degree=3,level=7,seed=3158,full=0,load=None):
    rng=np.random.default_rng(seed)
    opts=(n,degree,4,0,full,nu,delta)
    start=time.perf_counter()
    init=np.unique(np.array(list(generate(level,seed))+list(special(13))+list(special2(10))),axis=0)
    if load is not None:init=np.unique(np.vstack([init,load]),axis=0)
    S=np.array(list(generate(9,1243))+list(special(4)))
    F0,nf,dims=packed0(S,rng.normal(size=(len(S),12)),opts)
    cols,free=shrink(F0,nf)
    cols=cols[:free]
    O=[];R=[];Z=[];J=[]
    for r,q in zip(init,build(init)[1]):
        o=Floor(q,r[-1],delta)
        x=o.extreme(np.zeros(12))
        if x is None:continue
        O.append(o);R.append(r)
        Z.append(x);J.append(len(O)-1)
        y=o.extreme(rng.normal(size=12))
        if y is not None:Z.append(y);J.append(len(O)-1)
    R=np.array(R);Z=np.array(Z);J=np.array(J)
    T=np.concatenate(list(tensors(R,opts)))
    G=bil(T[J],Z)
    assert np.max(abs(packed0(R[J],Z,opts)[0]-G))<1.e-7
    H=[[]for i in R]
    for j,x in zip(J,Z):H[j].append(x)
    directions=standard(dims,mode=0)
    cnt=len(directions)
    print(tag,'shapes',len(R),'T',T.shape,'free',free,'seconds',round(time.perf_counter()-start,1),flush=True)
    for it in range(iters):
        if it%6==0 and it:
            directions=[d for j,d in enumerate(directions)if j<cnt or j>=len(z)-free or z[j+free]>1.e-6 or j>=len(directions)-26]
        W=G[:,nf:]
        F=np.c_[G[:,cols],conv(W,directions)]
        for inner in range(3):
            z,gap,mu=lp(F,free)
            bad=sorted(cuts(mu@W,dims,5.e-7),key=lambda a:-a[0])[:16]
            if not bad or inner>=2 or gap>1.e-5:break
            extra=[(i,x)for y,i,x in bad]
            directions+=extra
            F=np.c_[F,conv(W,extra)]
        w=direct(z,cols,nf,G.shape[1],directions)
        assert np.max(abs(F@z-G@w))<1.e-6
        np.savez_compressed(tag+'.npz',rows=R,cost=Z,idx=J,z=w,gap=gap,weights=mu,opts=opts,v=V,free=nf)
        scores=mat(T,w)
        idx=np.arange(len(R))if it%4==0 or it+1==iters else np.unique(np.r_[J[mu>1.e-7],rng.choice(len(R),min(45,len(R)),replace=False)])
        more=[];worst=1.
        for i in idx:
            val,x=oracle(O[i],np.array(H[i]),scores[i],steps=7)
            worst=min(val,worst)
            if val<.975*gap:
                H[i].append(x);more.append((val,i,x))
        directions+=[(i,x)for y,i,x in bad]
        print(tag,it,'gap',round(gap,10),'worst',round(float(worst),10),'negative',sum(q[0]<-1.e-7 for q in more),'new',len(more),'rows',len(G),'directions',len(directions),'seconds',round(time.perf_counter()-start,1),flush=True)
        if gap<5.e-8 and not bad:break
        if not more:
            if len(idx)==len(R)and not bad:break
            continue
        more.sort(key=lambda t:t[0])
        ids=[t[1]for t in more];X=np.stack([t[2]for t in more])
        keep=np.unique(np.r_[np.flatnonzero(mu>5.e-9),np.arange(max(0,len(G)-300),len(G))])
        G,J,Z=G[keep],J[keep],Z[keep]
        G=np.vstack((G,bil(T[ids],X)))
        J=np.r_[J,ids];Z=np.vstack((Z,X))
    return tag
if __name__=="__main__":
    compute(sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),*map(int,sys.argv[5:]))
