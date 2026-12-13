from game import *
import time
def probs(r,u,exponent=1,bias=None):
    J=triples(len(r))
    det=abs(np.linalg.det(r[J]))**2
    p=np.prod(u[J],axis=1)*det**exponent
    if bias is not None:p*=bias(r[J])
    return p/p.sum()
def stress(r,u,p,report=False,grad=None):
    n=len(r)
    T=triples(n)
    keep=np.where(p>1.e-12)[0]
    J=T[keep];p=p[keep]/p[keep].sum()
    m=len(p)
    marg=np.bincount(J.ravel(),weights=p.repeat(3),minlength=n)
    if np.min(marg)<1.e-10:raise ValueError("uncovered")
    dim=4*n+11*m
    cones=[cl.ZeroConeT(1)]+[cl.SecondOrderConeT(4)]*n+[cl.PSDTriangleConeT(6)]*(3*m)
    cost=psd(pieces(r))
    D=np.vstack([psd(H),psd(I)])
    M=sp.lil_matrix((1+4*n+63*m,dim))
    b=np.zeros(M.shape[0]);b[0]=-1
    M[0,:4*n:4]=marg
    M[1:4*n+1,:4*n]=sp.eye(4*n)
    g=np.zeros(dim)
    for t,J0 in enumerate(J):
        i0=1+4*n+t*63
        q0=4*n+11*t
        g[q0+8:q0+11]=-p[t]
        for k,i in enumerate(J0):
            ids=slice(i0+21*k,i0+21*(k+1))
            M[ids,i*4:i*4+4]=cost[i].T
            M[ids,q0:q0+8]=-D[:8].T
            M[ids,q0+8+k]=-D[8][:,None]
    s=cl.DefaultSettings();s.verbose=False;s.max_threads=1
    s.tol_gap_abs=s.tol_gap_rel=s.tol_feas=2.e-9
    sol=cl.DefaultSolver(sp.csc_matrix((dim,dim)),g,-M.tocsc(),b,cones,s).solve()
    if 'Solved' not in str(sol.status):raise ArithmeticError(sol.status)
    a=np.reshape(sol.x[:4*n],(n,4))
    A=np.einsum("ndij,nd->nij",pieces(r),a)
    value=1+3*sol.obj_val
    if grad is not None:
        Z=np.asarray(sol.z)[1+4*n:].reshape(-1,21)
        W=np.zeros((len(Z),6,6))
        W[:,idx[0],idx[1]]=Z/scale
        W[:,idx[1],idx[0]]=Z/scale
        W=(W[:,:3,:3]+W[:,3:,3:])+1j*(W[:,3:,:3]-W[:,:3,3:])
        Y=np.zeros_like(A)
        np.add.at(Y,J.ravel(),W)
        g=-2*np.einsum("ijk,ikl,il->ij",A,Y,r)
        t=np.array(sol.x)[4*n:].reshape(-1,11)[:,8:].sum(axis=1)
        h=p*(t+sol.obj_val*a[J,0].sum(axis=1))
        h-=p*sum(h)
        np.add.at(g,J.ravel(),(2*grad*h[:,None,None]*star(np.linalg.inv(r[J]))).reshape(-1,3))
        g-=r*np.einsum('ij,ij->i',r.conj(),g).real[:,None]
        z=np.bincount(J.ravel(),weights=h.repeat(3),minlength=n)
        return value,-3*(g+2*r*z[:,None])/np.sqrt(u[:,None])
    if report:print('mass',marg.round(4),'costs',a[:,0].round(5),'v',value,flush=True)
    return value,A,np.array(sol.x),marg
def known():
    root=np.exp(2j*np.pi/3)
    v=np.array([[1,0,0]]+[[1/np.sqrt(3),np.sqrt(2/3)*root**k,0] for k in range(3)]+[[0,0,1]])
    yield 'tetra',v,np.array([.5]*4+[1.])
    yield 'tt',np.array([[np.sqrt(1/3),np.sqrt(2/3)*root**j*(1-k),np.sqrt(2/3)*root**j*k] for k in range(2) for j in range(3)]),np.array([.5]*6)
    yield 'hesse',np.array([np.roll([0,1,-root**j],k)/np.sqrt(2) for k in range(3) for j in range(3)]),np.array([1/3]*9)
def corpus(n=6):
    x=np.load('../qutrit-interpolation-stress/corpus.npz')
    for f,k,r,w in zip(x["frame_id"],x["n"],x["rays"],x["weights"]):
        if k==n:yield str(f),r[:n],w[:n]
def test(group,values):
    t=time.perf_counter();low=np.full(len(values),np.inf)
    for f,r,u in group:
        assert np.linalg.norm(r.T@(u[:,None]*r.conj())-I)<1.e-6
        scores=[]
        for a in values:
            p=probs(r,u,a)
            if a==1:assert max(abs(np.bincount(triples(len(r)).ravel(),weights=p.repeat(3))-u))<1.e-6
            w,A,x,m=stress(r,u,p)
            scores.append(w)
        low=np.minimum(low,scores)
        print(f,*np.round(scores,9),round(time.perf_counter()-t,2),flush=True)
    print("worst",values,low)
if __name__=="__main__":
    test(known() if len(sys.argv)==1 else corpus(int(sys.argv[1])),[1,2,4] if len(sys.argv)<3 else list(map(float,sys.argv[2:])))
