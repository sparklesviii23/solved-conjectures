from minors import *
from formula import coeffs
from itertools import combinations
def setupSOC(r,options="",v=.79313):
    R=list(blocks(r,v));L,Y=reduced()
    idx=list(combinations_with_replacement(range(19),2))
    K=len(idx);Q=np.zeros((19,19,K))
    for k,(i,j) in enumerate(idx):Q[i,j,k]=Q[j,i,k]=1
    ii,jj=np.tril_indices(19)
    P0=traces.sum(axis=0)
    A=[np.einsum('i,j,ijk->k',P0,P0,Q),Q[ii,jj]*np.where(ii==jj,1,np.sqrt(2))[:,None]]
    C=[cl.ZeroConeT(1),cl.PSDTriangleConeT(19)]
    def add(T):
        A.append(svec(T));C.append(cl.PSDTriangleConeT(2*T.shape[-1]))
    def tind(U,X):
        add(tensor(U,X,Q))
        if "P" in options:add(tensor(U,X.conj(),Q))
    for i in [1,5]:
        A.append(Q[i,i+1]-Q[i+2,i+2]-Q[i+3,i+3])
        C.append(cl.NonnegativeConeT(1))
    add(tensor(L,Y,Q));add(tensor(L,Y.conj(),Q))
    for X in (L,Y):add(np.einsum('kij,kt->tij',X,Q[0]))
    for k,U in enumerate(R):
        add(adj(U,Q))
        add(np.einsum('kij,kt->tij',U,Q[0]))
        if "F" in options or k>=6:
            for X in (L,Y):tind(U,X)
        else:
            for i in [1,2,5,6]:add(np.einsum('kij,kt->tij',U,Q[i]))
    if "b" in options:
        # Products of nonnegative ternary slack traces with the diagonal
        # of each elementary plane, and binary witnesses with every diagonal.
        for i in range(6,9):
            u=np.trace(R[i],axis1=1,axis2=2).real
            for W in [L,Y]:
                add(np.einsum("kij,kt->tij",W,np.einsum("i,ikt->kt",u,Q)))
        for i in range(6):
            w=np.trace(R[i],axis1=1,axis2=2).real
            for j in range(6,9):
                add(np.einsum("kij,kt->tij",R[j],np.einsum("i,ikt->kt",w,Q)))
    if "s" in options:
        for i,j in combinations(range(6,9),2):
            u=np.trace(R[i],axis1=1,axis2=2).real
            w=np.trace(R[j],axis1=1,axis2=2).real
            A.append(np.einsum("i,j,ijk->k",u,w,Q))
            C.append(cl.NonnegativeConeT(1))
    if "c" in options:
        for i,j in permutations(range(6,9),2):
            u=np.trace(R[i],axis1=1,axis2=2).real
            add(np.einsum("kij,kt->tij",R[j],np.einsum("i,ikt->kt",u,Q)))
    if "h" in options:
        for i,j in combinations(range(6,9),2):
            for V in [R[j],R[j].conj()]:add(np.einsum("iab,jab,ijk->kab",R[i],V,Q))
    if "T" in options:
        for i,j in combinations(range(6,9),2):tind(R[i],R[j])
    if "D" in options:
        for i,j in [(0,2),(1,4),(3,5)]:tind(R[i],R[j])
    return Q,A,C,R
def solve(row,options,extra=None,v=.79313):
    Q,A,C,R=setupSOC(row,options,v)
    K=Q.shape[-1]
    if extra is not None:
        A.append(extra);C.append(cl.NonnegativeConeT(len(extra)))
    m=-sp.csc_matrix(np.vstack(A))
    b=np.zeros(m.shape[0]);b[0]=-1
    s=settings()
    s.max_iter=150
    S=cl.DefaultSolver(sp.csc_matrix((K,K)),np.zeros(K),m,b,C,s)
    M=np.einsum("i,ijk->jk",coeffs,profile(row,5,6,2,1))
    q=np.einsum('ij,ijt->t',M,Q[:9,:9])
    for f in [1.,.1,10.]:
        S.update(q=q*f);t=S.solve()
        if "v"in options:print("status",t.status,t.r_dual,t.r_prim,t.iterations,t.obj_val,t.obj_val_dual)
        if 'Infeasible' in str(t.status):return 'inf',None,None
        if 'Solved' not in str(t.status)or max(t.r_dual,t.r_prim)>1.e-6:continue
        X=Q@np.array(t.x)
        val=np.sum(M*X[:9,:9])
        if np.linalg.eigvalsh(X).min()<-2.e-6:continue
        return float(val),X,(Q,R)
    return 'skip',None,None
def inspect(X,R):
    L,Y=reduced()
    B=[*R,L,Y]
    def norms(i,j):
        return tuple(round(np.linalg.eigvalsh(tensor(B[i],W,X[:,:,None])[0]).min(),6) for W in [B[j],B[j].conj()])
    for k,J in [('bin',range(6)),('tri',range(6,9)),('plane',range(9,11))]:
        for l,H in [('bin',range(6)),('tri',range(6,9)),('plane',range(9,11))]:
            seq=[(norms(i,j),i,j)for i in J for j in H if i<j]
            if seq:print(k,l,*[min(seq,key=lambda x:x[0][a]) for a in range(2)])
if __name__=="__main__":
    d=np.load('strong.npz')
    t0=time.perf_counter()
    for i in np.argsort(d['vals'])[:2]:
        r=d['rows'][i]
        for op in sys.argv[1:]:
            v,X,a=solve(r,op)
            print("trial",i,op,v,time.perf_counter()-t0,flush=True)
            if X is not None and v<0:inspect(X,a[1])
