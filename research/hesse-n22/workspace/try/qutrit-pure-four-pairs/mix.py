from make import *
from itertools import combinations
def rays4():
    W,data=json.load(open('proof.json'))
    V=np.array(W,dtype=float)
    return rays(V[:,:,0]+1j*V[:,:,1])
e=np.array([0,0,1.],complex)
F=np.outer(e,e)
def candidates(r,mode=0):
    for ids in combinations(range(5),3):
        i,j,k=ids
        if k<4:x=r[k]
        else:
            x=np.cross(r[i],r[j]).conj()
            x[2]=0
            x=x/np.linalg.norm(x)
        X=np.stack([r[i],r[j],x],axis=1)
        G=[np.ones(3)]
        if mode:
            G.extend([np.roll(np.array([1.,1.,t]),h) for t in [.5,2.] for h in range(3)])
        for g in G:
            U,s,W=np.linalg.svd(X*g[None,:])
            yield ids,U@W
def solve(r,mode=0,alpha=.068):
    cand=list(candidates(r,mode))
    T=np.zeros((len(cand),5,3,3),complex)
    for i,(ids,X) in enumerate(cand):
        for j,k in enumerate(ids):
            T[i,k]=np.outer(X[:,j],X[:,j].conj())
    D=cost(r)
    sizes=T.trace(axis1=2,axis2=3).real
    w=cp.Variable(len(cand),nonneg=True)
    t=cp.Variable()
    c=[cp.sum(w)==1]
    for k in range(5):
        S=cp.reshape(w@T[:,k].reshape(len(cand),9),(3,3),order='C')
        if k<4:
            Y=D[k]@S@D[k]
            c+=[(alpha*(w@sizes[:,k])-t)*I-(Y+Y.H)/2 >>0]
        else:c+=[cp.real(S[2,2])+t<=alpha*(w@sizes[:,k])]
    prob=cp.Problem(cp.Maximize(t),c)
    val=prob.solve(solver="CLARABEL")
    return val,[(u,ids,X) for u,(ids,X) in zip(w.value,cand) if u>1.e-6]
if __name__=='__main__':
    r=rays4()
    for mode in [0,1]:
        for alpha in [.068,.055,.05,.045,.04,.035,.03,.025]:
            v,mix=solve(r,mode,alpha)
            print(mode,alpha,v,len(mix),flush=True)
