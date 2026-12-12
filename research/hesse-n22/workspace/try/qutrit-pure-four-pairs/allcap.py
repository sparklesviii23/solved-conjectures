from probe_p import *
def cap(r,steps=8,include=True):
    n=len(r)
    t=np.array(list(combinations(range(n),2)))
    tri=np.c_[t,np.full(len(t),n)]
    x=np.stack([r[t[:,0]],r[t[:,1]],np.cross(r[t[:,0]],r[t[:,1]]).conj()],axis=2)
    if include:
        tri=np.vstack([tri,triples(n)])
        x=np.concatenate([x,r[triples(n)].transpose(0,2,1)])
    C=np.concatenate([I-P(r),F[None]])
    W=C[tri]
    u,s,w=np.linalg.svd(x)
    U=u@w
    K=np.full((len(U),3),1/3)
    low=np.zeros(len(U))
    high=np.ones(len(U))
    for it in range(steps):
        M=(W*K[:,:,None,None]).reshape(-1,3,3)
        U,c=jacobi(M,np.arange(len(U)*3).reshape(-1,3),U,5 if it==0 else 2)
        errs=np.einsum("mtij,mit,mjt->mt",W,U.conj(),U).real
        high=np.minimum(high,errs.max(axis=1))
        low=np.maximum(low,c)
        K*=np.exp(5*(errs-c[:,None])/(1+it*.15))
        K/=K.sum(axis=1)[:,None]
    return np.c_[low,high]
if __name__=='__main__':
    data=[]
    for r,a in samples(1800,35):
        if max(abs(r[:,2])**2)>.637415:continue
        X=cap(r)
        data.append((X[:,0].min(),X[:,1].min(),r,a,X))
    print("worst",max(x[0] for x in data),"initial losses",sum(x[0]>alpha for x in data),sum(x[1]>alpha for x in data),len(data),flush=True)
    for t in sorted(data,key=lambda x:-x[0])[:3]:
        print(t[0:2],t[3],abs(t[2][:,2])**2,flush=True)
        print(abs(t[2]@t[2].conj().T)**2)
