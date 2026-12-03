"""Find mixtures by imposing matrix cuts at all three Bernstein coefficients."""
from pathlib import Path
import itertools,json,sys
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import linprog
from scipy import sparse
from families import orientation

index=int(sys.argv[1])
r=np.array([[complex(x,y) for x,y in row] for row in orientation(index)])/np.sqrt(3)
q=[null_space(v.conj()[None]) for v in r]
trip=list(itertools.combinations(range(8),3))
dirs=[]; coeff=[]
rng=np.random.default_rng(42)
def P(x):
    return np.outer(x,x.conj())/np.vdot(x,x).real
def pair(v):
    return np.stack((v.real,v.imag),axis=-1).tolist()
for t in trip:
    opts=[]; vectors=[]
    X=r[list(t)].T
    D=abs(np.linalg.det(X))**2
    for j in range(3):
        a,b,d=[t[(j+h)%3] for h in range(3)]
        U=q[a]
        _,V=np.linalg.eigh(U.conj().T@(P(r[d])-P(r[b]))@U)
        tests=[r[b],r[d],U@V[:,0],U@V[:,1]]+[rng.integers(-7,8,3)+1j*rng.integers(-7,8,3) for h in range(12)]
        for v in tests:
            x=U@(U.conj().T@v)
            if np.linalg.norm(x)<1e-8:
                v=x=U[:,0]
            B=P(x); other=U@U.conj().T-B
            o=np.zeros((8,2,2),complex)
            for i,M in [(b,B),(d,other)]:
                o[i]=D*q[i].conj().T@M@q[i]
            opts.append(o);vectors.append(pair(v))
    u,sv,vh=np.linalg.svd(X);U=u@vh
    o=np.zeros((8,2,2),complex)
    for j,i in enumerate(t):
        o[i]=D*q[i].conj().T@P(U[:,j])@q[i]
    opts.append(o);vectors.append(pair(U));coeff.append(opts);dirs.append(vectors)
A=np.array(coeff)
nt,h=A.shape[:2]
eq=sparse.hstack([sparse.kron(sparse.eye(nt),np.ones(h)),np.zeros((nt,1))])
def solve(lo,hi):
    weights=lambda x:np.array([3*x/4]*4+[3*(1-x)/4]*4)
    left,right=weights(lo/96),weights(hi/96)
    scales=np.zeros((3,nt,8))
    for j,t in enumerate(trip):
        for i in t:
            b,d=[x for x in t if x!=i]
            scales[:,j,i]=[left[b]*left[d],(left[b]*right[d]+right[b]*left[d])/2,right[b]*right[d]]
    cuts=[]
    def cut(p,i,v):
        row=np.einsum('i,thij,j->th',v.conj(),A[:,:,i],v).real*scales[p,:,i,None]
        cuts.append(np.r_[row.ravel(),-1])
    for p,i in itertools.product(range(3),range(8)):
        for v in np.eye(2):cut(p,i,v)
    for _ in range(35):
        res=linprog(np.r_[np.zeros(nt*h),1],A_ub=sparse.csr_matrix(cuts),b_ub=np.zeros(len(cuts)),A_eq=eq,b_eq=np.ones(nt),bounds=(0,None))
        assert res.success
        w=np.maximum(res.x[:-1].reshape(nt,h),0);w/=w.sum(axis=1,keepdims=True)
        M=np.einsum('th,thnij,ptn->pnij',w,A,scales)
        ev,V=np.linalg.eigh(M);mx=ev.max()
        if mx<.0830:break
        if res.fun>.0832 or mx-res.fun<1e-7:break
        for p,i in zip(*np.where(ev[:,:,-1]>res.fun+1e-8)):cut(p,i,V[p,i,:,-1])
    print('interval',lo,hi,'max',mx,flush=True)
    if mx>=.08325 and hi-lo>1:
        mid=(lo+hi)//2
        return solve(lo,mid)+solve(mid,hi)
    rows=[[[int(k),float(w[j,k]),dirs[j][k]] for k in np.flatnonzero(w[j]>0)] for j in range(nt)]
    return [dict(lo=lo,hi=hi,bound=int(np.ceil(mx*100000))+1,rows=rows)]
out=Path(__file__).with_name('certificate.json')
out.write_text(json.dumps(dict(index=index,intervals=solve(32,64))))
