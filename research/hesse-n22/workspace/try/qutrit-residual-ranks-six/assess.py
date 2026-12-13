from trainrank import *
import fitres
def frames(seed=157):
    q,p=frame(seed)
    # Columns q_i live in C^3. Compute independent representations per position.
    V=outer(q,q);w=p*3
    T=rankdata
    a=w[T]
    Q=np.array([np.linalg.svd(a.conj()[None,:])[2].conj().T[:,1:]for a in q])
    P=V[T]
    R=I-(col(a)*P).sum(axis=1)
    Z=roots(R)
    r=np.sort(np.where((np.arange(6)[None,:,None]==T[:,None,:]).any(axis=2),6,np.arange(6)[None,:]),axis=1)[:,:3]
    S=expand(T)[:,:,keep]
    E=np.zeros((len(T),23,6))
    for j in range(3):
        E[np.arange(len(T)),4*j,T[:,j]]=1.
    E[np.arange(len(T)),21,r[:,0]]=1.
    E[np.arange(len(T)),22,r[:,2]]=1.
    E[np.arange(len(T))[:,None],12,r]=1/3
    assert np.max(abs(S@E-np.eye(6)))<1.e-10
    fake=np.column_stack([np.zeros((len(T),5)),a,T])
    import ranks
    P0,Q0,C=inputs(q[T],Q[T],T,np.zeros((len(T),3)))
    old=ranks.variables
    ranks.variables=lambda R:(P0,Q0,C)
    H=pattern(fake,T,S,1)
    ranks.variables=old
    G=H[:,:30]@E
    A=H[:,30:,:12].reshape(len(T),-1,3,4)
    B=np.zeros((6,A.shape[1],4))
    for t,x in zip(T,A):
        for i,k in enumerate(t):B[k]+=x[:,i]/120
    err=max(np.max(abs(G.mean(axis=0))),np.max(abs(B)))
    print("rank audit",seed,len(T),H.shape[1],err)
    assert err<1.e-9
def inspect(tag):
    d=np.load(tag+'.npz');args=d['args'];v=float(d['v'])
    R=d["rows"];X=d["cost"];z=d["z"];mu=d["weights"]
    if X.shape[1]==22:G=fitres.rowscore(R,X,args)
    else:
        G=rowscore(R,X,args)
        h=np.einsum("tij,tj->ti",expand(R[:,8:11].astype(int))[:,:,keep],X)
        assert np.diff(h,axis=1).min()>-3.e-4
        assert abs(h.sum(axis=1)-2).max()<2.e-5
    gap=(G@z).min();nf=int(d['free'])
    e=mu@G
    ub=abs(e[:nf]).sum()+np.maximum(e[nf:],0.).sum()
    assert abs(gap-float(d['gap']))<1.e-6
    print(tag,"active",sum(mu>1.e-9),"gap",gap,"box dual",ub)
    B=np.einsum("tk,kij->tij",X[:,12:21],BI)
    s=X[:,:12].reshape(-1,3,4)[:,:,:2].sum(axis=2)
    assert abs(s.sum(axis=1)+tr(B)-2).max()<2.e-5
    print("mean price squares",mu@(s**2).sum(axis=1),mu@tr(B@B))
    print("outlier weight",mu@(abs(R[:,5:8]-.5)>=.1-1.e-10).any(axis=1))
if __name__=="__main__":
    for seed in range(157,162):frames(seed)
    for tag in ['../qutrit-residual-price-six/brief','../qutrit-residual-price-six/rich','rough']:inspect(tag)
