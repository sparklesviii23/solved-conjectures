from anchors import *
from scipy.optimize import differential_evolution
def make(Z):
    # Unit vector of amplitudes in the f row, projected plane block with norm <=1.
    z=Z[:,2].copy()
    f=z/norm(z)
    H=Z[:,:2]-f[:,None]*(f.conj()@Z[:,:2])[None,:]
    U,s,V=np.linalg.svd(H,full_matrices=False)
    W=(U*np.minimum(s,1))@V
    X=np.column_stack([W,f])
    return normalize(X),norm(X)**2
def samples(n=400,seed=144,m=4):
    g=np.random.default_rng(seed)
    for it in range(n):
        X=g.normal(size=(m,3))+1j*g.normal(size=(m,3))
        if it%3==0:X=X.real+0j
        if it%3==1:X[:,2]=1.
        if it%4==0:X[:,:2]*=g.random()
        yield make(X)
e=np.array([0,0,1.],complex)
F=P(e)
def pair_opt(r,steps=10):
    t=np.array(list(combinations(range(len(r)),2)))
    tri=np.c_[t,np.full(len(t),len(r))]
    R=np.vstack([r,e])
    C=I-P(R)
    C[-1]=F
    x=np.stack([r[t[:,0]],r[t[:,1]],np.cross(r[t[:,0]],r[t[:,1]]).conj()],axis=2)
    u,s,w=np.linalg.svd(x)
    U=u@w
    K=np.tile([.36,.36,.28],(len(t),1))
    d=I-P(r)
    W=C[tri]
    low=np.zeros(len(t))
    high=np.ones(len(t))
    record=None
    for it in range(steps):
        M=(W*K[:,:,None,None]).reshape(-1,3,3)
        U,c=jacobi(M,np.arange(len(t)*3).reshape(-1,3),U,6)
        errs=np.einsum("mtij,mit,mjt->mt",W,U.conj(),U).real
        high=np.minimum(high,errs.max(axis=1))
        low=np.maximum(low,c)
        K*=np.exp(3*(errs-c[:,None])/(1+it*.15))
        K/=K.sum(axis=1)[:,None]
        if record is None:record=errs.copy()
    return low,high,record
if __name__=='__main__':
    m=int(os.getenv("M",4))
    results=[]
    for r,a in samples(500,m=m):
        if max(abs(r[:,2])**2)>.637415:continue
        y,z,w=pair_opt(r,7)
        results.append((y.min(),z.min(),r,a,w))
    print("worst",max(x[0] for x in results),"initial losses",sum(x[0]>alpha for x in results),sum(x[1]>alpha for x in results),flush=True)
    for t in sorted(results,key=lambda x:-x[0])[:2]:
        print(t[0:2],t[3],abs(t[2][:,2])**2,flush=True)
        print(abs(t[2]@t[2].conj().T)**2)
