from channels import *
from scipy.optimize import linprog
def fit(G,free,cap=1.,reg=0.):
    z=len(G[0])
    R=linprog(np.r_[np.zeros(free),np.full(z-free,reg),-1.],A_ub=np.c_[-G,np.ones(len(G))],b_ub=np.zeros(len(G)),bounds=[(-cap,cap)]*free+[(0.,cap)]*(z-free)+[(None,None)],method='highs-ipm',options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-10})
    assert R.success,R.message
    return R.x[:-1],R.x[-1],-R.ineqlin.marginals
def init(R,v):
    _,Q=build(R)
    for i,(r,q) in enumerate(zip(R,Q)):
        o=Oracle(q,r[4],v)
        a=o.extreme(np.zeros(12))
        if a is not None:yield i,o,a
def panel(R,v,args):
    R=np.array(R)
    out=list(init(R,v))
    m=[i for i,o,a in out]
    R=R[m]
    X,free=features(R,*args)
    return R,X,free,[o for i,o,a in out],np.stack([a for i,o,a in out])
def train(tag,v,N,n,hn,lev,cards,batch,count,seed,reg=1.e-5):
    t=time.perf_counter()
    args=(N,n,hn,lev,cards)
    A=list(special(39))+list(generate(batch,seed))
    R,X,free,O,Z=panel(A,v,args)
    F=list(np.einsum('tij,tj->ti',X,Z))
    J=list(range(len(R)));B=list(Z);idx=J.copy()
    print("initial",X.shape,free,"time",time.perf_counter()-t,flush=True)
    for k in range(count):
        z,gap,mu=fit(np.array(F),free,reg=reg)
        act=set(np.array(J)[mu>1.e-9])
        np.savez(tag+'.npz',rows=R,cost=B,idx=J,z=z,gap=gap,weights=mu,args=args,v=v,free=free)
        print(k,"gap",gap,"active",len(act),"cuts",len(F),"max",max(abs(z)),"sum",sum(z[free:]),"time",time.perf_counter()-t,flush=True)
        if gap<1.e-7:break
        M=np.einsum("i,tij->tj",z,X)
        results=[]
        for i in idx:
            b=O[i].extreme(M[i])
            if b is None:continue
            val=M[i]@b
            results.append((val,i,b))
        results.sort(key=lambda t:t[0])
        print("  retained",len(results),"negative",sum(a<-1.e-7 for a,_,_ in results),"min",results[0][0],"at",R[results[0][1]].round(6),flush=True)
        bad=[r for r in results if r[0]<gap*.96]
        if not bad:break
        idx=list(range(len(R)))
        for _,i,b in bad:
            F.append(X[i]@b);J.append(i);B.append(b)
        if len(F)>3000:
            keep=np.unique(np.r_[np.arange(len(mu))[mu>1.e-11],np.arange(max(0,len(F)-1100),len(F))])
            F=[F[i] for i in keep];J=[J[i] for i in keep];B=[B[i] for i in keep]
    return gap
if __name__=="__main__":train(sys.argv[1],float(sys.argv[2]),*map(int,sys.argv[3:11]),*map(float,sys.argv[11:]))
